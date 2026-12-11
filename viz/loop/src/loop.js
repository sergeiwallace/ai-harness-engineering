import {
  BUDGET_ROUNDS,
  CONTROL_NAME,
  DEV_CASES,
  HELD_OUT_CASES,
  PROPOSALS,
  TARGET_CORRECT,
  gradeControl,
  gradeRule,
} from "./problem.js";

export function fraction(graded) {
  return (graded.correct / graded.total).toFixed(2);
}

function tally(graded) {
  return `${graded.correct} of ${graded.total}`;
}

function quoted(list) {
  const items = list.map((w) => `"${w}"`);
  if (items.length < 2) return items.join("");
  return `${items.slice(0, -1).join(", ")} and ${items.at(-1)}`;
}

function changes(from, to) {
  const added = to.filter((w) => !from.includes(w));
  const dropped = from.filter((w) => !to.includes(w));
  const parts = [];
  if (added.length) parts.push(`adds ${quoted(added)}`);
  if (dropped.length) parts.push(`drops ${quoted(dropped)}`);
  return parts.join(" and ");
}

function roundName(round) {
  return round === 0 ? "Baseline" : `Round ${round}`;
}

function roundId(round) {
  return round === 0 ? "baseline" : `round-${round}`;
}

export function runLoop() {
  const steps = [];
  const history = [];
  let best = null;
  let control = null;

  const snapshot = (fields) => ({
    rule: null,
    dev: null,
    held: null,
    control,
    best,
    history: history.map((h) => ({ ...h })),
    roundsUsed: history.length,
    verdict: null,
    ...fields,
  });

  steps.push({
    id: "goal",
    phase: "Setup",
    round: null,
    node: "goal",
    happens: "A person sets the goal and writes the labelled cases.",
    caption: `The task: flag spam. ${DEV_CASES.length} development cases are what the agent learns from. ${HELD_OUT_CASES.length} held-out cases are kept from it, so we can check that a gain is real.`,
    state: snapshot({}),
  });

  for (let round = 0; round < PROPOSALS.length && history.length < BUDGET_ROUNDS; round += 1) {
    const proposal = PROPOSALS[round];
    const rule = proposal.words;
    const id = roundId(round);
    const phase = roundName(round);
    const dev = gradeRule(rule, DEV_CASES);
    const held = gradeRule(rule, HELD_OUT_CASES);

    const base = best ? best.rule : null;
    steps.push({
      id: `${id}-propose`,
      phase,
      round,
      node: "propose",
      happens:
        round === 0
          ? `The loop starts from a simple rule: flag a message that contains ${quoted(rule)}.`
          : `The agent proposes a new rule: it ${changes(base, rule)}.`,
      caption: proposal.why,
      state: snapshot({ rule }),
    });

    const prevDev = best ? best.dev : null;
    steps.push({
      id: `${id}-dev`,
      phase,
      round,
      node: "dev",
      happens: `The rule gets ${tally(dev)} development cases right (${fraction(dev)}).`,
      caption:
        prevDev === null
          ? "Each case is run through the rule in your browser and compared with its label. This first number is the baseline to beat."
          : `The best kept rule got ${tally(prevDev)} (${fraction(prevDev)}). Each case is run through the rule in your browser and compared with its label.`,
      state: snapshot({ rule, dev }),
    });

    if (control === null) control = gradeControl(DEV_CASES);
    const controlLine =
      round === 0
        ? ` The negative control, "${CONTROL_NAME}", gets ${tally(control)} development cases right, ${control.correct < dev.correct ? "less than the rule, so the grading can tell a useless rule from a real one" : "no less than the rule, so the grading cannot be trusted yet"}.`
        : "";
    const prevHeld = best ? best.held : null;
    steps.push({
      id: `${id}-held`,
      phase,
      round,
      node: "held",
      happens: `On the held-out cases it gets ${tally(held)} right (${fraction(held)}).`,
      caption:
        (prevHeld === null
          ? "The agent never sees these cases or their results."
          : `The best kept rule got ${tally(prevHeld)}. The agent never sees these cases or their results.`) + controlLine,
      state: snapshot({ rule, dev, held }),
    });

    let verdict;
    let why;
    if (best === null) {
      verdict = "keep";
      why = "The first measured rule is kept as the baseline. Every later rule has to beat it.";
    } else if (dev.correct > best.dev.correct && held.correct >= best.held.correct) {
      verdict = "keep";
      why = `Development rose from ${tally(best.dev)} to ${tally(dev)} and held-out did not fall (${best.held.correct} to ${held.correct}), so the new rule becomes the best kept rule.`;
    } else {
      verdict = "revert";
      const reasons = [];
      if (dev.correct <= best.dev.correct) reasons.push(`development did not rise (${best.dev.correct} to ${dev.correct})`);
      if (held.correct < best.held.correct) reasons.push(`held-out fell from ${best.held.correct} to ${held.correct}`);
      why = `Development ${dev.correct > best.dev.correct ? `rose to ${tally(dev)}, but ` : ""}${reasons.join(" and ")}. The rule overfits the cases it was tuned on, so the loop goes back to the best kept rule. The agent is told only that it was reverted.`;
    }
    history.push({ round, rule, dev: dev.correct, held: held.correct, devTotal: dev.total, heldTotal: held.total, verdict });
    if (verdict === "keep") best = { round, rule, dev, held };

    steps.push({
      id: `${id}-ratchet`,
      phase,
      round,
      node: "ratchet",
      happens: verdict === "keep" ? "The ratchet keeps the rule." : "The ratchet reverts the rule.",
      caption: why,
      state: snapshot({ rule, dev, held, verdict }),
    });

    steps.push({
      id: `${id}-budget`,
      phase,
      round,
      node: "budget",
      happens: `${history.length} of ${BUDGET_ROUNDS} rounds of budget used.`,
      caption: `Each round costs one run of every case. The loop may spend ${BUDGET_ROUNDS} rounds in all, so ${BUDGET_ROUNDS - history.length} ${BUDGET_ROUNDS - history.length === 1 ? "is" : "are"} left.`,
      state: snapshot({ rule, dev, held, verdict }),
    });

    const reached = best.dev.correct >= TARGET_CORRECT;
    const spent = history.length >= BUDGET_ROUNDS;
    const outOfIdeas = round === PROPOSALS.length - 1;
    const stops = reached || spent || outOfIdeas;
    const stopWhy = reached
      ? `The best kept rule gets all ${TARGET_CORRECT} development cases right, so the loop stops.`
      : spent
        ? "The budget is spent, so the loop stops."
        : outOfIdeas
          ? "The agent has no rule left to try, so the loop stops."
          : `The best kept rule gets ${tally(best.dev)} development cases right, short of ${TARGET_CORRECT}, and budget is left, so another round starts.`;
    steps.push({
      id: `${id}-stop`,
      phase,
      round,
      node: "stop",
      happens: stops ? "The stop rule says stop." : "The stop rule says go on.",
      caption: `Stop when all ${TARGET_CORRECT} development cases pass or the budget runs out. ${stopWhy}`,
      state: snapshot({ rule, dev, held, verdict, stops }),
    });
    if (stops) break;
  }

  const reverted = history.filter((h) => h.verdict === "revert").map((h) => roundName(h.round).toLowerCase());
  const missed = best.held.results.filter((r) => !r.correct).map((r) => `"${r.text}"`);
  steps.push({
    id: "human",
    phase: "Checkpoint",
    round: null,
    node: "human",
    happens: "A person reviews the kept rule before it ships.",
    caption: `The kept rule gets ${tally(best.dev)} development and ${tally(best.held)} held-out cases right.${missed.length ? ` It still misses ${missed.join(" and ")}, a kind of spam no case taught it.` : ""}${reverted.length ? ` The log shows ${reverted.join(" and ")} was reverted.` : ""} The person decides whether that is good enough and what cases to add next.`,
    state: snapshot({ rule: best.rule, dev: best.dev, held: best.held, final: true }),
  });

  return steps;
}
