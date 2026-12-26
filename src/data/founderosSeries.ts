// The FounderOS blog series, in order. Single source for the series list on every post (bottom) and on /founder-os.
// A new part = one new line here. `short` is the label shown in the list; the full title is the link's tooltip.
export const founderosSeries = [
  { short: "The first version", title: "My New Operating System for Work", href: "/blog/my-new-operating-system-for-work" },
  { short: "One month later", title: "My Operating System, One Month Later", href: "/blog/my-operating-system-one-month-later" },
  { short: "Handing it to someone else", title: "The Real Test of a System Is Handing It to Someone Else", href: "/blog/the-real-test-of-a-system-is-handing-it-to-someone-else" },
  { short: "Not its tools", title: "The System Is Not Its Tools", href: "/blog/the-system-is-not-its-tools" },
  { short: "55% was overdue", title: "An Audit of My Follow-Up Pipeline Found 55% Was Overdue", href: "/blog/an-audit-of-my-follow-up-pipeline-found-55-was-overdue" },
  { short: "It closes the day", title: "My Operating System Now Closes the Day Without Me", href: "/blog/my-operating-system-now-closes-the-day-without-me" },
  { short: "An assistant on WhatsApp", title: "How to Run Your Own AI Assistant on WhatsApp for Free", href: "/blog/how-to-run-your-own-ai-assistant-on-whatsapp-for-free" },
  { short: "Books and a financial plan", title: "Neat Books and a Real Financial Plan, Without Learning Accounting", href: "/blog/neat-books-and-a-real-financial-plan-without-learning-accounting" },
  { short: "One screen for all agents", title: "One Screen for All My AI Agents", href: "/blog/one-screen-for-all-my-ai-agents" },
  { short: "Not Claude alone", title: "My System No Longer Runs on Claude Alone", href: "/blog/my-system-no-longer-runs-on-claude-alone" },
  { short: "Teaching it a skill", title: "Teaching My System a New Skill", href: "/blog/teaching-my-system-a-new-skill" },
  { short: "What is it all for", title: "Every To-Do Has to Feed Something", href: "/blog/every-to-do-has-to-feed-something" },
];

export function seriesPart(href: string) {
  const i = founderosSeries.findIndex((p) => p.href === href);
  return i < 0 ? null : i + 1;
}
