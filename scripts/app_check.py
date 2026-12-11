#!/usr/bin/env python3
from __future__ import annotations

import argparse
import functools
import http.server
import importlib.util
import re
import sys
import threading
from dataclasses import dataclass, field
from pathlib import Path

APP = "loop-visualization/app/"
VIEWPORTS = ((1920, 1080), (1280, 720))
SETTLE_MS = 700
CLICK_TIMEOUT_MS = 3000
EDGE_SLACK_PX = 10.0
HEAD_TOLERANCE_PX = 0.75
MIN_HEAD_SIDE_PX = 9.0
MIN_TEXT_PX = 12.0
LABEL_INSET_PX = 4.0
MIN_CAPTION_PX = 14.0
MIN_TEXT_CONTRAST = 4.5
MIN_SHAPE_CONTRAST = 3.0
SEEN_BY = {"walk": ("counter", "diagram", "controls"), "shapes": ("counter", "diagram", "panels"), "numbers": ("counter", "numbers")}
SAME_STATE = ("step", "caption", "devTally", "heldTally", "rule", "log", "control", "budget")
DEEP_LINK = "round-2-ratchet"
TALLY = re.compile(r"^(\d+) of (\d+) right \((\d\.\d\d)\)$")
COUNT = re.compile(r"^Step (\d+) of (\d+)$")
BUDGET = re.compile(r"^Budget: (\d+) of (\d+) rounds used$")
CONTROL = re.compile(r'^Negative control, "flag every message": (\d+) of (\d+) development cases right \((\d\.\d\d)\)\.$')
PAIR = re.compile(r"^(\d+) of (\d+)$")
CALL = re.compile(r"^(flagged|passed) ([✓✗])$")

SNAPSHOT_JS = """
() => {
  const pt = (svg, x, y) => {
    const p = svg.createSVGPoint(); p.x = x; p.y = y;
    const q = p.matrixTransform(svg.getScreenCTM());
    return [q.x, q.y];
  };
  const svg = document.getElementById('loop');
  const box = (e) => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
  const nodes = svg ? [...svg.querySelectorAll('g.node')].map((g) => ({
    id: g.dataset.node,
    active: g.classList.contains('active'),
    rect: box(g.querySelector('rect')),
    text: box(g.querySelector('text')),
  })) : [];
  const edges = svg ? [...svg.querySelectorAll('g.edge-group')].map((g) => {
    const line = g.querySelector('line.edge');
    const head = g.querySelector('polygon.arrowhead');
    const pts = head ? head.getAttribute('points').trim().split(/\\s+/).map((s) => s.split(',').map(Number)) : [];
    return {
      line: line ? [pt(svg, +line.getAttribute('x1'), +line.getAttribute('y1')), pt(svg, +line.getAttribute('x2'), +line.getAttribute('y2'))] : null,
      head: pts.map(([x, y]) => pt(svg, x, y)),
    };
  }) : [];
  const cases = (id) => [...document.querySelectorAll(`#${id} li`)].map((li) => ({
    text: li.querySelector('.msg')?.textContent ?? '',
    label: ({ 'spam': 'spam', 'not spam': 'ham' })[li.querySelector('.label')?.textContent?.trim() ?? ''] ?? '',
    labelText: li.querySelector('.label')?.textContent?.trim() ?? '',
    call: li.querySelector('.call')?.textContent ?? '',
    clipped: (() => { const m = li.querySelector('.msg'); return m ? m.scrollWidth > m.clientWidth + 1 : true; })(),
  }));
  const text = (id) => document.getElementById(id)?.textContent?.trim() ?? null;
  const fonts = [...document.body.querySelectorAll('*')]
    .filter((e) => !(e instanceof SVGElement) && e.getClientRects().length && e.checkVisibility({ opacityProperty: true, visibilityProperty: true }) && (() => { const r = e.getBoundingClientRect(); return r.right > 0 && r.bottom > 0 && r.left < innerWidth && r.top < innerHeight; })() && [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()))
    .map((e) => ({ sel: e.closest('.caption') ? 'caption' : (e.id || e.className || e.tagName), px: parseFloat(getComputedStyle(e).fontSize), box: box(e) }));
  const svgFonts = svg ? [...svg.querySelectorAll('text')].filter((t) => t.textContent.trim()).map((t) => {
    const r = t.getBoundingClientRect();
    return { text: t.textContent, px: r.height, box: [r.left, r.top, r.right, r.bottom] };
  }) : [];
  const rgba = (c) => {
    const m = (c || '').match(/[\\d.]+/g);
    if (!m || m.length < 3) return null;
    return [+m[0], +m[1], +m[2], m.length > 3 ? +m[3] : 1];
  };
  const lum = (rgb) => rgb.slice(0, 3).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; })
    .reduce((sum, v, i) => sum + v * [0.2126, 0.7152, 0.0722][i], 0);
  const ground = (e) => {
    const layers = [];
    const node = e.tagName === 'text' && e.closest('g.node');
    if (node) {
      const fill = rgba(getComputedStyle(node.querySelector('rect')).fill);
      if (fill) layers.push([fill[0], fill[1], fill[2], fill[3] * +getComputedStyle(node.querySelector('rect')).fillOpacity]);
    }
    for (let n = e instanceof SVGElement ? e.ownerSVGElement : e; n && !(layers.length && layers[layers.length - 1][3] >= 1); n = n.parentElement) {
      const bg = rgba(getComputedStyle(n).backgroundColor);
      if (bg && bg[3] > 0) layers.push(bg);
    }
    let out = [255, 255, 255];
    for (const [r, g, b, a] of layers.reverse()) out = [r, g, b].map((v, i) => a * v + (1 - a) * out[i]);
    return out;
  };
  const look = (e, paints) => {
    if (!e) return { why: 'is missing' };
    if (!e.checkVisibility({ opacityProperty: true, visibilityProperty: true })) return { why: 'is hidden' };
    const r = e.getBoundingClientRect();
    if (r.width < 1 && r.height < 1) return { why: 'has no size' };
    if (r.right <= 0 || r.bottom <= 0 || r.left >= innerWidth || r.top >= innerHeight) return { why: 'is off screen' };
    if (!paints) return {};
    const svgEl = e instanceof SVGElement;
    const cs = getComputedStyle(e);
    const prop = !svgEl ? 'color' : (e.tagName === 'line' || e.tagName === 'rect' ? 'stroke' : 'fill');
    if (svgEl && (cs[prop] === 'none' || (prop === 'stroke' && parseFloat(cs.strokeWidth) <= 0))) return { why: 'is not painted' };
    const fg = rgba(cs[prop]);
    if (!fg) return { why: 'is not painted' };
    let alpha = fg[3] * (svgEl ? +cs[prop + 'Opacity'] : 1);
    for (let n = e; n; n = n.parentElement) alpha *= +getComputedStyle(n).opacity;
    if (alpha <= 0) return { why: 'is transparent' };
    if (!svgEl) {
      const top = document.elementFromPoint((r.left + r.right) / 2, (r.top + r.bottom) / 2);
      if (top && !e.contains(top) && !top.contains(e)) return { why: 'is covered by another element' };
    }
    if (e.disabled) return {};
    const bg = ground(e);
    const seenFg = [0, 1, 2].map((i) => alpha * fg[i] + (1 - alpha) * bg[i]);
    const a = lum(seenFg);
    const b = lum(bg);
    return { contrast: (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05), text: !svgEl || e.tagName === 'text' };
  };
  const seen = [];
  const need = (group, what, e, paints = true) => seen.push({ group, what, ...look(e, paints) });
  if (svg) {
    svg.querySelectorAll('g.node').forEach((g) => { need('diagram', `node ${g.dataset.node} box`, g.querySelector('rect')); need('diagram', `node ${g.dataset.node} label`, g.querySelector('text')); });
    svg.querySelectorAll('g.edge-group').forEach((g, k) => {
      need('diagram', `arrow ${k + 1} shaft`, g.querySelector('line.edge'));
      need('diagram', `arrow ${k + 1} head`, g.querySelector('polygon.arrowhead'));
    });
    svg.querySelectorAll('text.edge-label').forEach((t) => need('diagram', `arrow label ${t.textContent}`, t));
  }
  need('diagram', 'diagram', svg, false);
  need('counter', '#count', document.getElementById('count'));
  ['prev', 'next', 'restart'].forEach((id) => need('controls', `#${id}`, document.getElementById(id)));
  ['dev-tally', 'held-tally', 'control'].forEach((id) => need('numbers', `#${id}`, document.getElementById(id)));
  need('numbers', 'budget line', document.querySelector('#budget .budget-label'));
  document.querySelectorAll('#rule .word').forEach((w) => need('numbers', `rule word ${w.textContent}`, w));
  document.querySelectorAll('#dev-cases li, #held-cases li').forEach((li) => {
    const name = li.querySelector('.msg')?.textContent ?? '?';
    ['.msg', '.label', '.call'].forEach((c) => need('numbers', `case ${name} ${c.slice(1)}`, li.querySelector(c)));
  });
  document.querySelectorAll('#log-body tr td').forEach((td, k) => need('numbers', `log cell ${k + 1}`, td));
  document.querySelectorAll('.panel, .caption, .controls, header').forEach((e) => need('panels', `the ${e.className} area`, e, false));
  return {
    step: document.body.dataset.step ?? null,
    count: text('count'),
    nodes, edges,
    dev: cases('dev-cases'), held: cases('held-cases'),
    devTally: text('dev-tally'), heldTally: text('held-tally'),
    rule: [...document.querySelectorAll('#rule .word')].map((w) => w.textContent),
    control: text('control'),
    budget: text('budget') ? document.querySelector('#budget .budget-label')?.textContent ?? null : null,
    pipsUsed: document.querySelectorAll('#budget .pip.used').length,
    log: [...document.querySelectorAll('#log-body tr')].filter((tr) => !tr.querySelector('.empty')).map((tr) => [...tr.children].map((td) => td.textContent)),
    verdict: document.querySelector('.hub-verdict')?.textContent ?? '',
    happens: text('happens'), caption: text('caption-text'),
    prevDisabled: document.getElementById('prev')?.disabled ?? null,
    nextDisabled: document.getElementById('next')?.disabled ?? null,
    viewport: [innerWidth, innerHeight],
    scroll: [document.documentElement.scrollWidth, document.documentElement.scrollHeight],
    fonts, svgFonts, seen,
    panels: [...document.querySelectorAll('.panel, .caption, .controls, header')].map((e) => ({ sel: e.className, box: box(e), over: e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2 })),
  };
}
"""


@dataclass
class Report:
    findings: list[str] = field(default_factory=list)
    states: int = 0

    def add(self, where: str, message: str) -> None:
        self.findings.append(f"{where}: {message}")


def tokens(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def ensure_playwright() -> None:
    if importlib.util.find_spec("playwright") is None:
        print("app_check: the playwright package is not importable by this python3", file=sys.stderr)
        sys.exit(2)


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args: object) -> None:
        return


def serve(root: Path) -> tuple[http.server.ThreadingHTTPServer, str]:
    handler = functools.partial(QuietHandler, directory=str(root))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}/{APP}"


def dist_to_rect(point: list[float], rect: list[float]) -> float:
    x, y = point
    left, top, right, bottom = rect
    inside = left <= x <= right and top <= y <= bottom
    dx = max(left - x, 0.0, x - right)
    dy = max(top - y, 0.0, y - bottom)
    if inside:
        return 0.0
    return (dx * dx + dy * dy) ** 0.5


def side_lengths(points: list[list[float]]) -> list[float]:
    out = []
    for i in range(len(points)):
        a, b = points[i], points[(i + 1) % len(points)]
        out.append(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5)
    return sorted(out)


def drawn_edges(snap: dict) -> list[tuple[str, str]]:
    found = []
    for edge in snap["edges"]:
        if not edge["line"] or len(edge["head"]) != 3:
            continue
        start = edge["line"][0]
        tip = edge["head"][0]
        src = min(snap["nodes"], key=lambda n: dist_to_rect(start, n["rect"]))
        dst = min(snap["nodes"], key=lambda n: dist_to_rect(tip, n["rect"]))
        if dist_to_rect(start, src["rect"]) <= EDGE_SLACK_PX and dist_to_rect(tip, dst["rect"]) <= EDGE_SLACK_PX and src is not dst:
            found.append((src["id"], dst["id"]))
    return found


def active(snap: dict) -> list[str]:
    return [n["id"] for n in snap["nodes"] if n["active"]]


def check_order(rep: Report, where: str, before: dict, after: dict) -> None:
    a, b = active(before), active(after)
    if len(b) != 1:
        rep.add(where, f"{len(b)} highlighted nodes, expected exactly one")
        return
    if len(a) != 1:
        rep.add(where, f"the step before showed {len(a)} highlighted nodes, expected exactly one")
        return
    if a == b:
        rep.add(where, f"the highlight stayed on {a[0]} although the step changed")
        return
    if (a[0], b[0]) not in drawn_edges(after):
        rep.add(where, f"the highlight moved from {a[0]} to {b[0]}, and no drawn arrow runs from {a[0]} to {b[0]}")


def check_shapes(rep: Report, where: str, snap: dict) -> None:
    if not snap["nodes"]:
        rep.add(where, "no loop diagram nodes rendered")
        return
    sizes = {(round(n["rect"][2] - n["rect"][0], 1), round(n["rect"][3] - n["rect"][1], 1)) for n in snap["nodes"]}
    if len(sizes) != 1:
        rep.add(where, f"loop nodes render at {len(sizes)} different sizes")
    for n in snap["nodes"]:
        r, t = n["rect"], n["text"]
        if t[0] < r[0] + LABEL_INSET_PX or t[2] > r[2] - LABEL_INSET_PX or t[1] < r[1] or t[3] > r[3]:
            rep.add(where, f"the label of node {n['id']} touches or spills past the edge of its box")
    if not snap["edges"]:
        rep.add(where, "no arrows drawn between the nodes")
        return
    heads = []
    for i, edge in enumerate(snap["edges"]):
        if len(edge["head"]) != 3 or not edge["line"]:
            rep.add(where, f"arrow {i + 1} has no arrowhead")
            continue
        sides = side_lengths(edge["head"])
        heads.append(sides)
        shaft = ((edge["line"][0][0] - edge["line"][1][0]) ** 2 + (edge["line"][0][1] - edge["line"][1][1]) ** 2) ** 0.5
        if shaft < sides[-1] * 1.5:
            rep.add(where, f"arrow {i + 1} has a shaft of {shaft:.1f}px, too short beside its {sides[-1]:.1f}px head")
        if sides[0] < MIN_HEAD_SIDE_PX:
            rep.add(where, f"arrow {i + 1} has a head side of {sides[0]:.1f}px, below {MIN_HEAD_SIDE_PX}px")
    for i, sides in enumerate(heads):
        for j, (s, ref) in enumerate(zip(sides, heads[0])):
            if abs(s - ref) > HEAD_TOLERANCE_PX:
                rep.add(where, f"arrowhead {i + 1} side {j + 1} is {s:.2f}px where arrowhead 1 is {ref:.2f}px")
                break
    pairs = drawn_edges(snap)
    if len(pairs) != len(snap["edges"]):
        rep.add(where, f"{len(snap['edges']) - len(pairs)} arrows do not start at one node and end at another")
    check_overlaps(rep, where, snap)


def boxes_meet(a: list[float], b: list[float]) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def segment_meets(box: list[float], a: list[float], b: list[float]) -> bool:
    length = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
    steps = max(1, int(length))
    for k in range(steps + 1):
        x = a[0] + (b[0] - a[0]) * k / steps
        y = a[1] + (b[1] - a[1]) * k / steps
        if box[0] - 1 <= x <= box[2] + 1 and box[1] - 1 <= y <= box[3] + 1:
            return True
    return False


def check_overlaps(rep: Report, where: str, snap: dict) -> None:
    labels = [t for t in snap["svgFonts"] if t.get("box")]
    for i, a in enumerate(labels):
        for b in labels[i + 1:]:
            if boxes_meet(a["box"], b["box"]):
                rep.add(where, f"diagram labels {a['text']!r} and {b['text']!r} overlap")
        for k, edge in enumerate(snap["edges"]):
            segments = [edge["line"]] if edge["line"] else []
            head = edge["head"]
            segments += [[head[j], head[(j + 1) % len(head)]] for j in range(len(head))]
            if any(segment_meets(a["box"], s0, s1) for s0, s1 in segments):
                rep.add(where, f"diagram label {a['text']!r} crosses arrow {k + 1}")


def check_seen(rep: Report, where: str, snap: dict, checks: set[str]) -> None:
    groups = {g for c in checks for g in SEEN_BY[c]}
    for e in snap["seen"]:
        if e["group"] not in groups:
            continue
        if "why" in e:
            rep.add(where, f"{e['what']} {e['why']}")
        elif "contrast" in e:
            floor = MIN_TEXT_CONTRAST if e["text"] else MIN_SHAPE_CONTRAST
            if e["contrast"] < floor:
                rep.add(where, f"{e['what']} has contrast {e['contrast']:.2f}:1 against its background, below {floor}:1")


def check_layout(rep: Report, where: str, snap: dict) -> None:
    vw, vh = snap["viewport"]
    sw, sh = snap["scroll"]
    if sw > vw or sh > vh:
        rep.add(where, f"the page is {sw}x{sh}, larger than the {vw}x{vh} window, so part of it is off screen")
    for panel in snap["panels"]:
        left, top, right, bottom = panel["box"]
        if left < -1 or top < -1 or right > vw + 1 or bottom > vh + 1:
            rep.add(where, f"the {panel['sel']} area runs off screen")
        if panel["over"]:
            rep.add(where, f"the {panel['sel']} area clips its content")
    for f in snap["fonts"]:
        floor = MIN_CAPTION_PX if f["sel"] == "caption" else MIN_TEXT_PX
        if f["px"] < floor:
            rep.add(where, f"text in {f['sel']} is {f['px']:.1f}px, below {floor}px")
    for f in snap["svgFonts"]:
        if f["px"] < MIN_TEXT_PX:
            rep.add(where, f"diagram text {f['text']!r} renders {f['px']:.1f}px tall, below {MIN_TEXT_PX}px")
    for kind in ("dev", "held"):
        for c in snap[kind]:
            if c["clipped"]:
                rep.add(where, f"the message {c['text']!r} is cut off")


def check_cases(rep: Report, where: str, snap: dict, kind: str) -> tuple[int, int] | None:
    cases = snap[kind]
    tally = snap[f"{kind}Tally"] or ""
    if not cases:
        rep.add(where, f"no {kind} cases shown")
        return None
    for c in cases:
        if not c["label"]:
            rep.add(where, f"the case {c['text']!r} has the label {c['labelText']!r}, not 'spam' or 'not spam'")
    if tally == "not run this round":
        if any(c["call"] != "not run" for c in cases):
            rep.add(where, f"{kind} cases show results although the tally says not run")
        return None
    m = TALLY.match(tally)
    if not m:
        rep.add(where, f"the {kind} tally {tally!r} is not 'N of M right (F)'")
        return None
    rule = snap["rule"]
    if not rule:
        rep.add(where, f"{kind} results are shown with no rule on screen")
        return None
    right = 0
    for c in cases:
        flagged = bool(tokens(c["text"]) & set(rule))
        correct = flagged == (c["label"] == "spam")
        right += correct
        cm = CALL.match(c["call"])
        if not cm:
            rep.add(where, f"case {c['text']!r} shows {c['call']!r}, not flagged or passed with a mark")
            continue
        if (cm.group(1) == "flagged") != flagged:
            rep.add(where, f"case {c['text']!r} shows {cm.group(1)}, but the rule {rule} {'matches' if flagged else 'does not match'} it")
        if (cm.group(2) == "✓") != correct:
            rep.add(where, f"case {c['text']!r} is marked {cm.group(2)} against its label {c['label']}")
    shown, total, frac = int(m.group(1)), int(m.group(2)), m.group(3)
    if (shown, total) != (right, len(cases)):
        rep.add(where, f"the {kind} tally shows {shown} of {total}, the shown rule gets {right} of {len(cases)}")
    if frac != f"{shown / total:.2f}":
        rep.add(where, f"the {kind} tally fraction {frac} is not {shown}/{total}")
    return right, len(cases)


def rule_counts(snap: dict, rule: list[str], kind: str) -> int:
    return sum((bool(tokens(c["text"]) & set(rule))) == (c["label"] == "spam") for c in snap[kind])


def check_numbers(rep: Report, where: str, snap: dict) -> None:
    check_cases(rep, where, snap, "dev")
    check_cases(rep, where, snap, "held")
    cm = CONTROL.match(snap["control"] or "")
    if cm:
        spam = sum(c["label"] == "spam" for c in snap["dev"])
        if (int(cm.group(1)), int(cm.group(2))) != (spam, len(snap["dev"])):
            rep.add(where, f"the control shows {cm.group(1)} of {cm.group(2)}, flagging every message gets {spam} of {len(snap['dev'])}")
        elif int(cm.group(2)) and f"{int(cm.group(1)) / int(cm.group(2)):.2f}" != cm.group(3):
            rep.add(where, f"the control shows {cm.group(3)} for {cm.group(1)} of {cm.group(2)}")
    elif not (snap["control"] or "").endswith("not run yet."):
        rep.add(where, f"the control line {snap['control']!r} is not a computed result")
    best = None
    for i, row in enumerate(snap["log"]):
        if len(row) != 5:
            rep.add(where, f"log row {i + 1} has {len(row)} cells")
            continue
        if row[0] != ("Baseline" if i == 0 else str(i)):
            rep.add(where, f"log row {i + 1} is labelled {row[0]!r}, expected {'Baseline' if i == 0 else str(i)!r}")
        rule = [w.strip() for w in row[1].split(",") if w.strip()]
        d, h = PAIR.match(row[2]), PAIR.match(row[3])
        if not d or not h:
            rep.add(where, f"log row {i + 1} counts {row[2]!r} {row[3]!r} are not 'N of M'")
            continue
        dc, hc = rule_counts(snap, rule, "dev"), rule_counts(snap, rule, "held")
        if (int(d.group(2)), int(h.group(2))) != (len(snap["dev"]), len(snap["held"])):
            rep.add(where, f"log row {i + 1} counts out of {d.group(2)} and {h.group(2)}, the page shows {len(snap['dev'])} and {len(snap['held'])} cases")
        if int(d.group(1)) != dc or int(h.group(1)) != hc:
            rep.add(where, f"log row {i + 1} shows {row[2]} and {row[3]}, the rule {rule} gets {dc} and {hc}")
        keep = best is None or (dc > best[0] and hc >= best[1])
        if row[4] != ("kept" if keep else "reverted"):
            rep.add(where, f"log row {i + 1} says {row[4]}, the ratchet rule says {'kept' if keep else 'reverted'}")
        if keep:
            best = (dc, hc)
    bm = BUDGET.match(snap["budget"] or "")
    if not bm:
        rep.add(where, f"the budget line {snap['budget']!r} is not 'Budget: N of M rounds used'")
    else:
        if int(bm.group(1)) != len(snap["log"]):
            rep.add(where, f"the budget says {bm.group(1)} rounds used, the log has {len(snap['log'])}")
        if snap["pipsUsed"] != int(bm.group(1)):
            rep.add(where, f"the budget meter fills {snap['pipsUsed']} of its marks for {bm.group(1)} rounds")
    if active(snap) == ["ratchet"] and snap["log"] and snap["verdict"] != snap["log"][-1][4]:
        rep.add(where, f"the diagram says {snap['verdict']!r}, the log says {snap['log'][-1][4]!r}")


def check_story(rep: Report, snaps: list[dict]) -> None:
    last = snaps[-1]
    verdicts = [row[4] for row in last["log"] if len(row) == 5]
    if "kept" not in verdicts[1:]:
        rep.add("story", "no round after the baseline is kept, so nothing climbs")
    if "reverted" not in verdicts:
        rep.add("story", "no round is reverted, so the held-out cases never catch anything")
    seen = {n for s in snaps for n in active(s)}
    for node in ("goal", "propose", "dev", "held", "ratchet", "budget", "stop", "human"):
        if node not in seen:
            rep.add("story", f"the walk never reaches the {node} step")
    if active(last) != ["human"]:
        rep.add("story", "the last step is not the human checkpoint")
    cm = CONTROL.match(last["control"] or "")
    if not cm or not last["log"]:
        rep.add("story", "the negative control never runs")
    else:
        base = PAIR.match(last["log"][0][2])
        if base and int(cm.group(1)) >= int(base.group(1)):
            rep.add("story", "the negative control does as well as the baseline rule")


def settle(page, motion: bool) -> None:
    page.wait_for_timeout(SETTLE_MS if motion else 60)


def snap(page) -> dict:
    return page.evaluate(SNAPSHOT_JS)


def step_number(rep: Report, where: str, s: dict) -> tuple[int, int] | None:
    m = COUNT.match(s["count"] or "")
    if not m:
        rep.add(where, f"the step counter {s['count']!r} is not 'Step N of M'")
        return None
    return int(m.group(1)), int(m.group(2))


def walk_forward(rep: Report, page, label: str, how: str, shots: Path | None, motion: bool, checks: set[str]) -> list[dict]:
    states = [snap(page)]
    pos = step_number(rep, f"{label} step 1", states[0])
    if pos is None:
        return states
    if pos[0] != 1:
        rep.add(f"{label}", f"the app opened on step {pos[0]}, not step 1")
    total = pos[1]
    if total < 1:
        rep.add(f"{label} step 1", f"the step counter says there are {total} steps")
        rep.states += 1
        return states
    if "walk" in checks and states[0]["prevDisabled"] is not True:
        rep.add(f"{label} step 1", "Back is enabled on the first step")
    for n in range(1, total + 1):
        where = f"{label} step {n} ({states[-1]['step']})"
        cur = states[-1]
        if shots is not None:
            page.screenshot(path=str(shots / f"{label}-{n:02d}-{cur['step']}.png"))
        check_seen(rep, where, cur, checks)
        if "shapes" in checks:
            check_shapes(rep, where, cur)
            check_layout(rep, where, cur)
        if "numbers" in checks:
            check_numbers(rep, where, cur)
        if n == total:
            if "walk" in checks and cur["nextDisabled"] is not True:
                rep.add(where, "Next is enabled on the last step")
            break
        if how == "click":
            press(rep, page, where, "#next")
        else:
            page.keyboard.press("ArrowRight")
        settle(page, motion)
        after = snap(page)
        got = step_number(rep, where, after)
        if got is not None and got[1] != total:
            rep.add(where, f"the step counter's total changed from {total} to {got[1]}")
        if got is None or got[0] != n + 1:
            rep.add(where, f"{how} on Next did not move to step {n + 1} (counter says {after['count']!r})")
            states.append(after)
            break
        if "walk" in checks:
            check_order(rep, f"{label} step {n + 1} ({after['step']})", cur, after)
        states.append(after)
    rep.states += len(states)
    return states


def press(rep: Report, page, where: str, selector: str) -> None:
    from playwright.sync_api import Error

    try:
        page.click(selector, timeout=CLICK_TIMEOUT_MS)
    except Error:
        rep.add(where, f"there is no clickable {selector} button")


def check_state(rep: Report, where: str, s: dict, ref: dict) -> None:
    if active(s) != active(ref):
        rep.add(where, f"the highlight is on {active(s)}, the walk showed {active(ref)} on this step")
    for key in SAME_STATE:
        if s[key] != ref[key]:
            rep.add(where, f"the {key} differs from what the walk showed on this step")


def check_controls(rep: Report, page, label: str, states: list[dict], motion: bool) -> None:
    total = len(states)
    def at(expect: int, what: str) -> None:
        settle(page, motion)
        s = snap(page)
        got = step_number(rep, f"{label} {what}", s)
        if got is not None and got[0] != expect:
            rep.add(f"{label} {what}", f"expected step {expect}, the counter says {got[0]}")
        if got is not None and got[1] != total:
            rep.add(f"{label} {what}", f"the step counter's total changed from {total} to {got[1]}")
        check_state(rep, f"{label} {what}", s, states[expect - 1])

    press(rep, page, f"{label} Back button", "#prev")
    at(total - 1, "Back button")
    page.keyboard.press("ArrowLeft")
    at(total - 2, "left arrow")
    page.keyboard.press("End")
    at(total, "End key")
    press(rep, page, f"{label} Restart button", "#restart")
    at(1, "Restart button")
    page.keyboard.press("End")
    page.keyboard.press("Home")
    at(1, "Home key")


def watch(page, errors: list[str]) -> None:
    page.on("console", lambda m: errors.append(f"console {m.type}: {m.text}") if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: errors.append(f"page error: {e}"))
    page.on("requestfailed", lambda r: errors.append(f"request failed: {r.url}"))
    page.on("response", lambda r: errors.append(f"HTTP {r.status}: {r.url}") if r.status >= 400 else None)


def run(checks: set[str], root: Path, shots: Path | None, url: str | None) -> Report:
    ensure_playwright()
    from playwright.sync_api import sync_playwright

    rep = Report()
    server = None
    if url is None:
        if not (root / APP / "index.html").is_file():
            rep.add("app", f"{APP}index.html does not exist")
            return rep
        server, url = serve(root)
    if shots is not None:
        shots.mkdir(parents=True, exist_ok=True)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for (w, h), how in zip(VIEWPORTS, ("click", "key")):
                label = f"{w}x{h}-{how}"
                motion = "walk" in checks and how == "click"
                ctx = browser.new_context(viewport={"width": w, "height": h}, reduced_motion="no-preference" if motion else "reduce")
                page = ctx.new_page()
                errors: list[str] = []
                watch(page, errors)
                page.goto(url, wait_until="networkidle")
                settle(page, motion)
                states = walk_forward(rep, page, label, how, shots if "walk" in checks else None, motion, checks)
                total = len(states)
                if "walk" in checks and total <= 3:
                    rep.add(label, f"the walk has {total} steps, too few to try Back, the left arrow, End, Restart and Home")
                elif "walk" in checks:
                    check_controls(rep, page, label, states, motion)
                    page.goto(f"{url}#{DEEP_LINK}", wait_until="networkidle")
                    page.reload(wait_until="networkidle")
                    settle(page, motion)
                    linked = snap(page)
                    refs = [s for s in states if s["step"] == DEEP_LINK]
                    if linked["step"] != DEEP_LINK or not refs:
                        rep.add(label, f"the link #{DEEP_LINK} does not open that step")
                    else:
                        check_state(rep, f"{label} link #{DEEP_LINK}", linked, refs[0])
                if "numbers" in checks and how == "click" and states:
                    check_story(rep, states)
                if "walk" in checks:
                    for e in errors:
                        rep.add(label, e)
                ctx.close()
            browser.close()
    finally:
        if server is not None:
            server.shutdown()
    return rep


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="app_check.py")
    parser.add_argument("check", choices=("walk", "shapes", "numbers"))
    parser.add_argument("--shots", type=Path, default=None)
    parser.add_argument("--url", default=None)
    args = parser.parse_args(argv)
    rep = run({args.check}, Path.cwd(), args.shots, args.url)
    for f in rep.findings:
        print(f)
    print(f"{args.check}: {rep.states} states, {len(rep.findings)} findings")
    return 1 if rep.findings or rep.states == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
