import { animate } from "motion";
import steps from "./scenario.json";
import "./style.css";

const SVG = "http://www.w3.org/2000/svg";

const NODES = [
  { id: "goal", label: ["Goal and", "case set"] },
  { id: "propose", label: ["Agent", "proposes"] },
  { id: "checks", label: ["Deterministic", "checks"] },
  { id: "judge", label: ["Model judge", "(advisory)"] },
  { id: "heldout", label: ["Held-out cases", "and controls"] },
  { id: "ratchet", label: ["Ratchet: keep", "or revert"] },
  { id: "budget", label: ["Budget and", "stop rule"] },
  { id: "human", label: ["Human", "checkpoint"] },
];

const NODE_W = 150;
const NODE_H = 60;
const CENTER = { x: 330, y: 250 };
const RADIUS = { x: 245, y: 190 };

NODES.forEach((node, i) => {
  const angle = -Math.PI / 2 + (i * 2 * Math.PI) / NODES.length;
  node.x = CENTER.x + RADIUS.x * Math.cos(angle);
  node.y = CENTER.y + RADIUS.y * Math.sin(angle);
});
const nodeById = Object.fromEntries(NODES.map((n) => [n.id, n]));

const CHART = { w: 600, h: 300, left: 58, right: 48, top: 18, bottom: 48, min: 0.5, max: 0.9, rounds: 3 };
const TARGET = 0.8;

const reducedQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

const el = (id) => document.getElementById(id);
const ui = {
  loop: el("loop"),
  chart: el("chart"),
  stats: el("stats"),
  phase: el("phase"),
  count: el("count"),
  caption: el("caption"),
  happens: el("happens"),
  text: el("caption-text"),
  prev: el("prev"),
  play: el("play"),
  next: el("next"),
  speed: el("speed"),
  scrub: el("scrub"),
};

let index = 0;
let playing = false;
let timer = null;
let speed = 1;

function svg(tag, attrs = {}, parent = null) {
  const node = document.createElementNS(SVG, tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, String(value));
  if (parent) parent.appendChild(node);
  return node;
}

function reduced() {
  return reducedQuery.matches;
}

function tween(target, keyframes, options = {}) {
  if (reduced()) return null;
  const duration = (options.duration ?? 0.5) / Math.max(1, speed);
  return animate(target, keyframes, { ...options, duration });
}

function edgePoint(from, to) {
  const dx = to.x - from.x;
  const dy = to.y - from.y;
  const scale = Math.min((NODE_W / 2 + 6) / Math.abs(dx || 1e-6), (NODE_H / 2 + 6) / Math.abs(dy || 1e-6));
  return { x: from.x + dx * scale, y: from.y + dy * scale };
}

const loopParts = {};

function buildLoop() {
  const defs = svg("defs", {}, ui.loop);
  const marker = svg("marker", { id: "arrow", viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" }, defs);
  svg("path", { d: "M0,0 L10,5 L0,10 z", class: "arrowhead" }, marker);

  const edges = svg("g", { class: "edges" }, ui.loop);
  for (let i = 0; i < NODES.length; i += 1) {
    const from = NODES[i];
    const to = NODES[(i + 1) % NODES.length];
    const a = edgePoint(from, to);
    const b = edgePoint(to, from);
    svg("line", { x1: a.x, y1: a.y, x2: b.x, y2: b.y, class: "edge", "marker-end": "url(#arrow)" }, edges);
  }
  const budget = nodeById.budget;
  const propose = nodeById.propose;
  const start = { x: budget.x + 20, y: budget.y - NODE_H / 2 - 4 };
  const end = { x: propose.x - 20, y: propose.y + NODE_H / 2 + 4 };
  const control = { x: CENTER.x, y: CENTER.y + 170 };
  svg("path", { d: `M${start.x},${start.y} Q${control.x},${control.y} ${end.x},${end.y}`, class: "edge back", "marker-end": "url(#arrow)" }, edges);
  const mid = { x: (start.x + 2 * control.x + end.x) / 4, y: (start.y + 2 * control.y + end.y) / 4 };
  const back = svg("text", { x: mid.x, y: mid.y - 12, class: "edge-label" }, edges);
  back.textContent = "next round";

  const hub = svg("g", { class: "hub" }, ui.loop);
  loopParts.round = svg("text", { x: CENTER.x, y: CENTER.y - 40, class: "hub-round" }, hub);
  loopParts.verdict = svg("text", { x: CENTER.x, y: CENTER.y - 2, class: "hub-verdict" }, hub);

  loopParts.nodes = {};
  const layer = svg("g", { class: "nodes" }, ui.loop);
  for (const node of NODES) {
    const g = svg("g", { class: "node", "data-node": node.id }, layer);
    svg("rect", { x: node.x - NODE_W / 2, y: node.y - NODE_H / 2, width: NODE_W, height: NODE_H, rx: 12 }, g);
    const text = svg("text", { x: node.x, y: node.y - 4 }, g);
    node.label.forEach((line, i) => {
      const span = svg("tspan", { x: node.x, dy: i === 0 ? -4 : 22 }, text);
      span.textContent = line;
    });
    loopParts.nodes[node.id] = g;
  }
  loopParts.token = svg("circle", { r: 9, cx: 0, cy: 0, class: "token" }, ui.loop);
  loopParts.tokenAt = null;
}

function moveToken(nodeId) {
  const to = nodeById[nodeId];
  const from = loopParts.tokenAt ? nodeById[loopParts.tokenAt] : to;
  const ty = to.y - NODE_H / 2 - 2;
  const fy = from.y - NODE_H / 2 - 2;
  const token = loopParts.token;
  token.style.transform = `translate(${to.x}px, ${ty}px)`;
  if (from !== to) {
    tween(token, { transform: [`translate(${from.x}px, ${fy}px)`, `translate(${to.x}px, ${ty}px)`] }, { duration: 0.6, ease: "easeInOut" });
  }
  loopParts.tokenAt = nodeId;
}

function x(round) {
  return CHART.left + (round / CHART.rounds) * (CHART.w - CHART.left - CHART.right);
}

function y(score) {
  return CHART.top + ((CHART.max - score) / (CHART.max - CHART.min)) * (CHART.h - CHART.top - CHART.bottom);
}

const chartParts = {};

function buildChart() {
  const axis = svg("g", { class: "axis" }, ui.chart);
  for (let s = CHART.min; s <= CHART.max + 1e-9; s += 0.1) {
    svg("line", { x1: CHART.left, x2: CHART.w - CHART.right, y1: y(s), y2: y(s), class: "grid" }, axis);
    const label = svg("text", { x: CHART.left - 8, y: y(s) + 5, class: "tick y" }, axis);
    label.textContent = s.toFixed(1);
  }
  for (let r = 0; r <= CHART.rounds; r += 1) {
    const label = svg("text", { x: x(r), y: CHART.h - CHART.bottom + 24, class: "tick x" }, axis);
    label.textContent = r === 0 ? "baseline" : `round ${r}`;
  }
  svg("line", { x1: CHART.left, x2: CHART.w - CHART.right, y1: y(TARGET), y2: y(TARGET), class: "target" }, axis);
  const target = svg("text", { x: CHART.left + 6, y: y(TARGET) - 8, class: "target-label" }, axis);
  target.textContent = "target 0.80";
  chartParts.line = svg("path", { class: "best-line", pathLength: 1 }, ui.chart);
  chartParts.points = svg("g", { class: "points" }, ui.chart);
  chartParts.lineKey = "";
}

function bestPath(rounds) {
  let best = null;
  const pts = [];
  for (const r of rounds) {
    if (r.outcome === "baseline" || r.outcome === "kept") best = best === null ? r.score : Math.max(best, r.score);
    if (best !== null && r.outcome !== "pending") pts.push([x(r.round), y(best)]);
  }
  if (pts.length === 0) return "";
  let d = `M${pts[0][0]},${pts[0][1]}`;
  for (let i = 1; i < pts.length; i += 1) d += ` H${pts[i][0]} V${pts[i][1]}`;
  return d;
}

function renderChart(state, prevState) {
  const d = bestPath(state.rounds);
  const line = chartParts.line;
  if (d !== chartParts.lineKey) {
    line.setAttribute("d", d);
    const grew = d.length > chartParts.lineKey.length;
    chartParts.lineKey = d;
    line.style.strokeDasharray = "1";
    line.style.strokeDashoffset = "0";
    if (grew && d) tween(line, { strokeDashoffset: [1, 0] }, { duration: 0.9, ease: "easeOut" });
  }
  const before = new Map((prevState?.rounds ?? []).map((r) => [r.round, r.outcome]));
  chartParts.points.replaceChildren();
  for (const r of state.rounds) {
    const g = svg("g", { class: `point ${r.outcome}`, "data-round": r.round }, chartParts.points);
    const cx = x(r.round);
    const cy = y(r.score);
    svg("circle", { cx, cy, r: 9 }, g);
    if (r.outcome === "reverted") {
      svg("path", { d: `M${cx - 5},${cy - 5} L${cx + 5},${cy + 5} M${cx + 5},${cy - 5} L${cx - 5},${cy + 5}`, class: "cross" }, g);
    }
    const first = r.round === 0;
    const label = svg("text", { x: first ? cx + 6 : cx, y: cy - 16, class: `point-label${first ? " start" : ""}` }, g);
    const word = { baseline: "baseline", kept: "kept", reverted: "reverted", pending: "candidate" }[r.outcome];
    label.textContent = `${r.score.toFixed(3).replace(/0+$/, "").replace(/\.$/, "")} ${word}`;
    if (before.get(r.round) !== r.outcome) {
      tween(g, { opacity: [0, 1], scale: [0.4, 1] }, { duration: 0.5, ease: "backOut" });
    }
  }
}

function money(n) {
  return `$${n.toFixed(2)}`;
}

function renderStats(state) {
  const rows = [
    ["Best kept score", state.best === null ? "not measured yet" : state.best.toFixed(3)],
    ["Candidate score", state.candidate === null ? "none this step" : state.candidate.toFixed(3)],
    ["Held-out cases", state.heldOut === null ? "not run yet" : `${state.heldOut.pass} of ${state.heldOut.total} pass`],
    ["Negative control", state.control === null ? "not run yet" : state.control],
    ["Model judge, advisory", state.judge === null ? "none this step" : `${state.judge} of 5`],
  ];
  ui.stats.replaceChildren();
  for (const [term, value] of rows) {
    const dt = document.createElement("dt");
    dt.textContent = term;
    const dd = document.createElement("dd");
    dd.textContent = value;
    ui.stats.append(dt, dd);
  }
  const dt = document.createElement("dt");
  dt.textContent = "Budget spent";
  const dd = document.createElement("dd");
  dd.className = "budget";
  const meter = document.createElement("div");
  meter.className = "meter";
  meter.setAttribute("role", "meter");
  meter.setAttribute("aria-valuemin", "0");
  meter.setAttribute("aria-valuemax", String(state.budget.limit));
  meter.setAttribute("aria-valuenow", String(state.budget.used));
  meter.setAttribute("aria-label", "Budget spent");
  const fill = document.createElement("div");
  fill.className = "fill";
  const pct = (100 * state.budget.used) / state.budget.limit;
  fill.style.width = `${pct}%`;
  meter.append(fill);
  const label = document.createElement("span");
  label.textContent = `${money(state.budget.used)} of ${money(state.budget.limit)}`;
  dd.append(meter, label);
  ui.stats.append(dt, dd);
  const from = renderStats.lastPct ?? pct;
  if (from !== pct) tween(fill, { width: [`${from}%`, `${pct}%`] }, { duration: 0.6, ease: "easeOut" });
  renderStats.lastPct = pct;
}

function renderLoop(state, step) {
  for (const [id, g] of Object.entries(loopParts.nodes)) {
    const active = id === state.node;
    g.classList.toggle("active", active);
    if (active) tween(g, { scale: [1, 1.08, 1] }, { duration: 0.6 });
  }
  moveToken(state.node);
  loopParts.round.textContent = state.round === 0 ? step.phase : `Round ${state.round}`;
  const verdict = { keep: "kept", revert: "reverted", stop: "loop stops" }[state.verdict] ?? "";
  loopParts.verdict.textContent = verdict;
  loopParts.verdict.setAttribute("class", `hub-verdict ${state.verdict ?? ""}`);
  if (verdict) tween(loopParts.verdict, { opacity: [0, 1], scale: [0.6, 1] }, { duration: 0.5, ease: "backOut" });
}

function renderCaption(step) {
  ui.happens.textContent = step.happens;
  ui.text.textContent = step.caption;
  tween(ui.caption, { opacity: [0, 1], y: [14, 0] }, { duration: 0.45, ease: "easeOut" });
}

function render(prevIndex) {
  const step = steps[index];
  const prevState = prevIndex === null ? null : steps[prevIndex].state;
  ui.phase.textContent = step.phase;
  ui.count.textContent = `Step ${index + 1} of ${steps.length}`;
  ui.scrub.value = String(index + 1);
  ui.scrub.setAttribute("aria-valuetext", `Step ${index + 1} of ${steps.length}: ${step.happens}`);
  ui.prev.disabled = index === 0;
  ui.next.disabled = index === steps.length - 1;
  renderLoop(step.state, step);
  renderChart(step.state, prevState);
  renderStats(step.state);
  renderCaption(step);
  document.body.dataset.step = step.id;
  if (window.location.hash !== `#${step.id}`) history.replaceState(null, "", `#${step.id}`);
}

function go(target) {
  const next = Math.max(0, Math.min(steps.length - 1, target));
  if (next === index && ui.happens.textContent) return;
  const prev = index;
  index = next;
  render(prev);
  schedule();
}

function dwell(step) {
  return (2600 + step.caption.length * 38) / speed;
}

function schedule() {
  clearTimeout(timer);
  timer = null;
  if (!playing) return;
  if (index >= steps.length - 1) {
    setPlaying(false);
    return;
  }
  timer = setTimeout(() => go(index + 1), dwell(steps[index]));
}

function setPlaying(value) {
  playing = value;
  document.body.dataset.playing = String(value);
  ui.play.innerHTML = value ? "&#10074;&#10074; Pause" : "&#9654; Play";
  ui.play.setAttribute("aria-label", value ? "Pause" : "Play");
  ui.play.setAttribute("aria-pressed", String(value));
  schedule();
}

function togglePlay() {
  if (!playing && index === steps.length - 1) {
    index = 0;
    render(null);
  }
  setPlaying(!playing);
}

function syncReduced() {
  document.body.dataset.reducedMotion = String(reduced());
}

function init() {
  ui.scrub.max = String(steps.length);
  buildLoop();
  buildChart();
  syncReduced();
  reducedQuery.addEventListener("change", syncReduced);
  ui.prev.addEventListener("click", () => go(index - 1));
  ui.next.addEventListener("click", () => go(index + 1));
  ui.play.addEventListener("click", togglePlay);
  ui.speed.addEventListener("change", () => {
    speed = Number(ui.speed.value);
    schedule();
  });
  ui.scrub.addEventListener("input", () => go(Number(ui.scrub.value) - 1));
  document.addEventListener("keydown", (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey) return;
    const tag = event.target.tagName;
    if (event.key === " " && tag !== "SELECT") {
      event.preventDefault();
      togglePlay();
    } else if (tag === "SELECT" || tag === "INPUT") {
      return;
    } else if (event.key === "ArrowRight") {
      event.preventDefault();
      go(index + 1);
    } else if (event.key === "ArrowLeft") {
      event.preventDefault();
      go(index - 1);
    } else if (event.key === "Home") {
      event.preventDefault();
      go(0);
    } else if (event.key === "End") {
      event.preventDefault();
      go(steps.length - 1);
    }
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
