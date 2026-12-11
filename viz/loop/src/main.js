import { animate } from "motion";
import { EDGES, HUB, NODE, NODES, VIEW, edgeGeometry, nodeById } from "./graph.js";
import { fraction, runLoop } from "./loop.js";
import { BUDGET_ROUNDS, CONTROL_NAME, DEV_CASES, HELD_OUT_CASES, words } from "./problem.js";
import "./style.css";

const SVG = "http://www.w3.org/2000/svg";
const steps = runLoop();
const reducedQuery = window.matchMedia("(prefers-reduced-motion: reduce)");
const el = (id) => document.getElementById(id);
const ui = {
  loop: el("loop"),
  phase: el("phase"),
  count: el("count"),
  caption: el("caption"),
  happens: el("happens"),
  text: el("caption-text"),
  ruleTitle: el("rule-title"),
  rule: el("rule"),
  best: el("best"),
  logBody: el("log-body"),
  budget: el("budget"),
  devCases: el("dev-cases"),
  devTally: el("dev-tally"),
  heldCases: el("held-cases"),
  heldTally: el("held-tally"),
  control: el("control"),
  restart: el("restart"),
  prev: el("prev"),
  next: el("next"),
  play: el("play"),
};

let index = 0;
let playing = false;
let timer = null;
const parts = { nodes: {}, edges: [] };

function svg(tag, attrs = {}, parent = null) {
  const node = document.createElementNS(SVG, tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, String(value));
  if (parent) parent.appendChild(node);
  return node;
}

function tween(target, keyframes, options = {}) {
  if (reducedQuery.matches) return null;
  return animate(target, keyframes, { duration: 0.45, ...options });
}

function buildLoop() {
  ui.loop.setAttribute("viewBox", `0 0 ${VIEW.w} ${VIEW.h}`);
  const edges = svg("g", { class: "edges" }, ui.loop);
  for (const edge of EDGES) {
    const g = edgeGeometry(edge);
    const group = svg("g", { class: "edge-group" }, edges);
    const line = svg("line", { x1: g.start.x, y1: g.start.y, x2: g.base.x, y2: g.base.y, class: "edge" }, group);
    const head = svg("polygon", { points: g.head.map((p) => `${p.x},${p.y}`).join(" "), class: "arrowhead" }, group);
    if (edge.label) {
      const vertical = Math.abs(g.uy) > Math.abs(g.ux);
      const mid = { x: (g.start.x + g.tip.x) / 2, y: (g.start.y + g.tip.y) / 2 };
      const label = svg("text", {
        x: vertical ? mid.x + 12 : mid.x,
        y: vertical ? mid.y + 6 : mid.y - 12,
        class: `edge-label${vertical ? " side" : ""}`,
      }, group);
      label.textContent = edge.label;
    }
    parts.edges.push({ edge, geometry: g, group, line, head });
  }

  const hub = svg("g", { class: "hub" }, ui.loop);
  parts.round = svg("text", { x: HUB.x, y: HUB.y - 7, class: "hub-round" }, hub);
  parts.verdict = svg("text", { x: HUB.x, y: HUB.y + 27, class: "hub-verdict" }, hub);

  const layer = svg("g", { class: "nodes" }, ui.loop);
  for (const node of NODES) {
    const g = svg("g", { class: "node", "data-node": node.id }, layer);
    svg("rect", { x: node.x - NODE.w / 2, y: node.y - NODE.h / 2, width: NODE.w, height: NODE.h, rx: 12 }, g);
    const text = svg("text", { x: node.x, y: node.y }, g);
    node.label.forEach((line, i) => {
      const span = svg("tspan", { x: node.x, dy: i === 0 ? -6 : 24 }, text);
      span.textContent = line;
    });
    parts.nodes[node.id] = g;
  }
  parts.token = svg("circle", { r: 8, cx: 0, cy: 0, class: "token" }, ui.loop);
  parts.tokenAt = null;
}

function edgeBetween(from, to) {
  return parts.edges.find((e) => e.edge.from === from && e.edge.to === to) ?? null;
}

function renderLoop(step) {
  const from = parts.tokenAt;
  for (const [id, g] of Object.entries(parts.nodes)) {
    const active = id === step.node;
    g.classList.toggle("active", active);
    if (active) g.setAttribute("aria-current", "step");
    else g.removeAttribute("aria-current");
  }
  const travelled = from ? edgeBetween(from, step.node) : null;
  for (const e of parts.edges) e.group.classList.toggle("travelled", e === travelled);
  const to = nodeById[step.node];
  const token = parts.token;
  const end = { x: to.x, y: to.y - NODE.h / 2 };
  token.setAttribute("cx", end.x);
  token.setAttribute("cy", end.y);
  if (travelled) {
    const g = travelled.geometry;
    tween(token, { cx: [g.start.x, g.tip.x, end.x], cy: [g.start.y, g.tip.y, end.y] }, { duration: 0.6, ease: "easeInOut" });
    tween(parts.nodes[step.node], { scale: [1, 1.06, 1] }, { duration: 0.5 });
  }
  parts.tokenAt = step.node;
  parts.round.textContent = step.phase;
  const verdict = { keep: "kept", revert: "reverted" }[step.state.verdict] ?? "";
  parts.verdict.textContent = step.node === "ratchet" || step.node === "budget" || step.node === "stop" ? verdict : "";
  parts.verdict.setAttribute("class", `hub-verdict ${step.state.verdict ?? ""}`);
}

function ruleWords(rule) {
  const frag = document.createDocumentFragment();
  for (const word of rule) {
    const chip = document.createElement("span");
    chip.className = "word";
    chip.textContent = word;
    frag.append(chip);
  }
  return frag;
}

function renderRule(step) {
  const { rule, best, final } = step.state;
  ui.ruleTitle.textContent = final ? "Kept rule" : "Rule being tried";
  ui.rule.replaceChildren();
  if (rule) {
    ui.rule.append("Flag as spam if a message contains ");
    ui.rule.append(ruleWords(rule));
  } else {
    ui.rule.textContent = "No rule yet.";
  }
  ui.best.textContent = best
    ? `Best kept so far: ${best.rule.join(", ")} (${best.dev.correct} of ${best.dev.total} dev, ${best.held.correct} of ${best.held.total} held-out)`
    : "Best kept so far: none yet";
}

function renderLog(step) {
  ui.logBody.replaceChildren();
  for (const h of step.state.history) {
    const tr = document.createElement("tr");
    tr.className = h.verdict;
    const cells = [
      h.round === 0 ? "Baseline" : String(h.round),
      h.rule.join(", "),
      `${h.dev} of ${h.devTotal}`,
      `${h.held} of ${h.heldTotal}`,
      h.verdict === "keep" ? "kept" : "reverted",
    ];
    for (const value of cells) {
      const td = document.createElement("td");
      td.textContent = value;
      tr.append(td);
    }
    ui.logBody.append(tr);
  }
  if (step.state.history.length === 0) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");
    td.colSpan = 5;
    td.className = "empty";
    td.textContent = "No round has run yet.";
    tr.append(td);
    ui.logBody.append(tr);
  }
}

function renderBudget(step) {
  const used = step.state.roundsUsed;
  ui.budget.replaceChildren();
  const label = document.createElement("span");
  label.className = "budget-label";
  label.textContent = `Budget: ${used} of ${BUDGET_ROUNDS} rounds used`;
  const pips = document.createElement("span");
  pips.className = "pips";
  pips.setAttribute("role", "meter");
  pips.setAttribute("aria-label", "Rounds of budget used");
  pips.setAttribute("aria-valuemin", "0");
  pips.setAttribute("aria-valuemax", String(BUDGET_ROUNDS));
  pips.setAttribute("aria-valuenow", String(used));
  for (let i = 0; i < BUDGET_ROUNDS; i += 1) {
    const pip = document.createElement("span");
    pip.className = i < used ? "pip used" : "pip";
    pips.append(pip);
  }
  ui.budget.append(label, pips);
}

function marked(text, rule) {
  const frag = document.createDocumentFragment();
  const hits = new Set(rule ?? []);
  for (const piece of text.split(/([A-Za-z0-9]+)/)) {
    if (piece && hits.has(piece.toLowerCase()) && words(piece).length === 1) {
      const m = document.createElement("mark");
      m.textContent = piece;
      frag.append(m);
    } else if (piece) {
      frag.append(piece);
    }
  }
  return frag;
}

function renderCases(list, cases, graded, rule, tally, fresh) {
  list.replaceChildren();
  cases.forEach((c, i) => {
    const li = document.createElement("li");
    const result = graded ? graded.results[i] : null;
    li.className = `case${result ? (result.correct ? " right" : " wrong") : ""}`;
    li.dataset.label = c.spam ? "spam" : "ham";
    const msg = document.createElement("span");
    msg.className = "msg";
    msg.append(marked(c.text, graded ? rule : null));
    const label = document.createElement("span");
    label.className = `label ${c.spam ? "spam" : "ham"}`;
    label.textContent = c.spam ? "spam" : "not spam";
    const call = document.createElement("span");
    call.className = "call";
    if (result) {
      call.dataset.flagged = String(result.flagged);
      call.textContent = `${result.flagged ? "flagged" : "passed"} ${result.correct ? "✓" : "✗"}`;
    } else {
      call.textContent = "not run";
    }
    li.append(msg, label, call);
    list.append(li);
  });
  tally.textContent = graded ? `${graded.correct} of ${graded.total} right (${fraction(graded)})` : "not run this round";
  if (graded && fresh) tween(list.querySelectorAll(".call"), { opacity: [0, 1] }, { duration: 0.35 });
}

function renderControl(step) {
  const c = step.state.control;
  ui.control.textContent = c
    ? `Negative control, "${CONTROL_NAME}": ${c.correct} of ${c.total} development cases right (${fraction(c)}).`
    : `Negative control, "${CONTROL_NAME}": not run yet.`;
}

function render(prevIndex) {
  const step = steps[index];
  const prev = prevIndex === null ? null : steps[prevIndex];
  ui.phase.textContent = step.phase;
  ui.count.textContent = `Step ${index + 1} of ${steps.length}`;
  ui.restart.disabled = index === 0;
  ui.prev.disabled = index === 0;
  ui.next.disabled = index === steps.length - 1;
  if (prevIndex === null || Math.abs(prevIndex - index) !== 1) parts.tokenAt = null;
  if (prev && prevIndex === index + 1) parts.tokenAt = null;
  renderLoop(step);
  renderRule(step);
  renderLog(step);
  renderBudget(step);
  const devFresh = !prev || prev.state.dev !== step.state.dev;
  const heldFresh = !prev || prev.state.held !== step.state.held;
  renderCases(ui.devCases, DEV_CASES, step.state.dev, step.state.rule, ui.devTally, devFresh);
  renderCases(ui.heldCases, HELD_OUT_CASES, step.state.held, step.state.rule, ui.heldTally, heldFresh);
  renderControl(step);
  ui.happens.textContent = step.happens;
  ui.text.textContent = step.caption;
  tween(ui.caption, { opacity: [0, 1] }, { duration: 0.3 });
  document.body.dataset.step = step.id;
  if (window.location.hash !== `#${step.id}`) history.replaceState(null, "", `#${step.id}`);
}

function go(target) {
  const next = Math.max(0, Math.min(steps.length - 1, target));
  if (next === index) return;
  const prev = index;
  index = next;
  render(prev);
  schedule();
}

function schedule() {
  clearTimeout(timer);
  timer = null;
  if (!playing) return;
  if (index >= steps.length - 1) {
    setPlaying(false);
    return;
  }
  timer = setTimeout(() => go(index + 1), 2600 + steps[index].caption.length * 30);
}

function setPlaying(value) {
  playing = value;
  document.body.dataset.playing = String(value);
  ui.play.textContent = value ? "❚❚ Pause" : "▶ Play";
  ui.play.setAttribute("aria-label", value ? "Pause" : "Play");
  ui.play.setAttribute("aria-pressed", String(value));
  schedule();
}

function togglePlay() {
  if (!playing && index === steps.length - 1) go(0);
  setPlaying(!playing);
}

function init() {
  buildLoop();
  ui.restart.addEventListener("click", () => go(0));
  ui.prev.addEventListener("click", () => go(index - 1));
  ui.next.addEventListener("click", () => go(index + 1));
  ui.play.addEventListener("click", togglePlay);
  document.addEventListener("keydown", (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    const keys = {
      ArrowRight: () => go(index + 1),
      ArrowLeft: () => go(index - 1),
      PageDown: () => go(index + 1),
      PageUp: () => go(index - 1),
      Home: () => go(0),
      End: () => go(steps.length - 1),
      " ": togglePlay,
    };
    const act = keys[event.key];
    if (!act) return;
    event.preventDefault();
    act();
  });
  document.addEventListener("keyup", (event) => {
    if (event.key === " ") event.preventDefault();
  });
  const fromHash = steps.findIndex((s) => `#${s.id}` === window.location.hash);
  index = fromHash >= 0 ? fromHash : 0;
  render(null);
  setPlaying(false);
}

init();
