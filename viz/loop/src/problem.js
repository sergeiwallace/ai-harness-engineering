export const TASK = "Flag spam messages";

export const DEV_CASES = [
  { text: "FREE gift card, claim it now", spam: true },
  { text: "You are our lucky winner", spam: true },
  { text: "Claim your cash prize today", spam: true },
  { text: "Cheap meds, no prescription", spam: true },
  { text: "Winner! Free cruise for two", spam: true },
  { text: "Urgent: verify your account", spam: true },
  { text: "Pizza at lunch, it's free", spam: false },
  { text: "Meeting moved to 3pm", spam: false },
  { text: "November invoice attached", spam: false },
  { text: "Can you review my pull request?", spam: false },
  { text: "Dinner on Sunday for Dad", spam: false },
  { text: "Account password changed", spam: false },
];

export const HELD_OUT_CASES = [
  { text: "Claim your free reward", spam: true },
  { text: "Winner: you won a phone", spam: true },
  { text: "Lowest loan rates, apply now", spam: true },
  { text: "The free trial ends Friday", spam: false },
  { text: "Your account statement is ready", spam: false },
  { text: "Standup is cancelled today", spam: false },
];

export const PROPOSALS = [
  {
    words: ["free"],
    why: "The starting rule a person wrote: flag any message with the word free.",
  },
  {
    words: ["free", "winner", "claim"],
    why: "Spam it missed says winner and claim, so the agent adds both words.",
  },
  {
    words: ["free", "winner", "claim", "meds", "account"],
    why: "To catch the spam it still misses, it adds meds and account, words copied straight from those messages.",
  },
  {
    words: ["winner", "claim", "cheap", "urgent"],
    why: "Starting again from the kept rule, it drops free, which also appears in normal messages, and adds cheap and urgent.",
  },
];

export const BUDGET_ROUNDS = 5;
export const TARGET_CORRECT = DEV_CASES.length;
export const CONTROL_NAME = "flag every message";

export function words(text) {
  return text.toLowerCase().match(/[a-z0-9]+/g) ?? [];
}

export function flags(rule, text) {
  const found = new Set(words(text));
  return rule.some((word) => found.has(word));
}

export function grade(predict, cases) {
  const results = cases.map((c) => {
    const flagged = predict(c.text);
    return { ...c, flagged, correct: flagged === c.spam };
  });
  return { results, correct: results.filter((r) => r.correct).length, total: cases.length };
}

export function gradeRule(rule, cases) {
  return grade((text) => flags(rule, text), cases);
}

export function gradeControl(cases) {
  return grade(() => true, cases);
}
