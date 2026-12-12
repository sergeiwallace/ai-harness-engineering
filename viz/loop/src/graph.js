export const VIEW = { w: 920, h: 330 };
export const NODE = { w: 172, h: 76 };
export const ARROW = { length: 14, width: 12 };

const COL = [100, 340, 580, 820];
const ROW = [70, 260];

export const NODES = [
  { id: "goal", label: ["Goal and", "labelled cases"], x: COL[0], y: ROW[0] },
  { id: "propose", label: ["Agent proposes", "a new rule"], x: COL[1], y: ROW[0] },
  { id: "dev", label: ["Check the", "dev cases"], x: COL[2], y: ROW[0] },
  { id: "held", label: ["Held-out cases", "and a control"], x: COL[3], y: ROW[0] },
  { id: "ratchet", label: ["Ratchet: keep", "or revert"], x: COL[3], y: ROW[1] },
  { id: "budget", label: ["Spend one", "budget round"], x: COL[2], y: ROW[1] },
  { id: "stop", label: ["Stop rule:", "stop or go on"], x: COL[1], y: ROW[1] },
  { id: "human", label: ["Human", "checkpoint"], x: COL[0], y: ROW[1] },
];

export const EDGES = [
  { from: "goal", to: "propose" },
  { from: "propose", to: "dev" },
  { from: "dev", to: "held" },
  { from: "held", to: "ratchet" },
  { from: "ratchet", to: "budget" },
  { from: "budget", to: "stop" },
  { from: "stop", to: "propose", label: "next round" },
  { from: "stop", to: "human", label: "stop" },
];

export const HUB = { x: (COL[1] + COL[3]) / 2, y: (ROW[0] + ROW[1]) / 2 };

export const nodeById = Object.fromEntries(NODES.map((n) => [n.id, n]));

function border(node, ux, uy) {
  const tx = ux === 0 ? Infinity : NODE.w / 2 / Math.abs(ux);
  const ty = uy === 0 ? Infinity : NODE.h / 2 / Math.abs(uy);
  const t = Math.min(tx, ty);
  return { x: node.x + ux * t, y: node.y + uy * t };
}

export function edgeGeometry(edge, gap = 4) {
  const a = nodeById[edge.from];
  const b = nodeById[edge.to];
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const len = Math.hypot(dx, dy);
  const ux = dx / len;
  const uy = dy / len;
  const s = border(a, ux, uy);
  const e = border(b, -ux, -uy);
  const start = { x: s.x + ux * gap, y: s.y + uy * gap };
  const tip = { x: e.x - ux * gap, y: e.y - uy * gap };
  const base = { x: tip.x - ux * ARROW.length, y: tip.y - uy * ARROW.length };
  const px = -uy * (ARROW.width / 2);
  const py = ux * (ARROW.width / 2);
  const head = [tip, { x: base.x + px, y: base.y + py }, { x: base.x - px, y: base.y - py }];
  return { start, base, tip, head, ux, uy };
}
