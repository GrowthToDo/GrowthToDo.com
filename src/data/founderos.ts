// FounderOS history: one source for the changelog (/founder-os/changelog, newest first) and the timeline
// (/founder-os/timeline, oldest first). Add new entries at the top of `changelog`. Moved here 8 Dec 2026.
// summary: one line for the timeline. milestone: an icon name (see timeline.astro) marks a turning point.

export type Post = { label: string; href: string };
export type Entry = { date: string; summary: string; milestone?: string; phase: string; title: string; items: string[]; readMore?: Post[] };

// The series, for linking entries to where they are written about.
export const PART1 = { label: "My New Operating System for Work", href: "/blog/my-new-operating-system-for-work" };
export const PART2 = { label: "My Operating System, One Month Later", href: "/blog/my-operating-system-one-month-later" };
export const PART3 = { label: "The Real Test of a System", href: "/blog/the-real-test-of-a-system-is-handing-it-to-someone-else" };
export const PART4 = { label: "The System Is Not Its Tools", href: "/blog/the-system-is-not-its-tools" };
export const PART5 = { label: "An Audit of My Follow-Up Pipeline Found 55% Was Overdue", href: "/blog/an-audit-of-my-follow-up-pipeline-found-55-was-overdue" };
export const PART6 = { label: "My Operating System Now Closes the Day Without Me", href: "/blog/my-operating-system-now-closes-the-day-without-me" };
export const PART9 = { label: "One Screen for All My AI Agents", href: "/blog/one-screen-for-all-my-ai-agents" };
export const PART10 = { label: "My System No Longer Runs on Claude Alone", href: "/blog/my-system-no-longer-runs-on-claude-alone" };
export const PART11 = { label: "Teaching My System a New Skill", href: "/blog/teaching-my-system-a-new-skill" };
export const PART12 = { label: "Every To-Do Has to Feed Something", href: "/blog/every-to-do-has-to-feed-something" };

// Newest first. A living log; dates are when the change went in.
export const changelog: Entry[] = [
  {
    date: "2026-12-25",
    summary: "Up to three to-dos get researched and drafted while I sleep, and the drafts wait for me in the morning.",
    milestone: "moon",
    phase: "Night shift",
    title: "It started preparing work overnight",
    items: [
      "Every night at 2 it picks up to three open to-dos, does the research and leaves a draft for each. A message just after 7 lists what is ready.",
      "It only prepares. It cannot send, publish, buy, book, delete or contact anyone, and health, family and money to-dos are off limits.",
      "The to-do stays open until I have used the draft or thrown it away.",
      "To-dos the log already shows as finished now close themselves each night, and duplicates get merged. Every line removed is kept in a file.",
      "The weekly review moved into the phone chat: three questions, and it saves the answers.",
      "Agents running in the background got their own section on the screen, showing what each one is doing, with a button to stop it.",
    ],
  },
  {
    date: "2026-12-23",
    summary: "Outreach and contacts moved out of spreadsheets, and the whole screen now runs on the computer that never switches off.",
    phase: "Cockpit",
    title: "The agent screen became Cockpit",
    items: [
      "The page that showed my agents grew tabs for the working doc, content, outreach, team, finance, health, contacts, the weekly review and the map. It is called Cockpit now.",
      "Outreach from several spreadsheets came together in one tab, with a daily queue, message drafts and follow-up dates.",
      "Outreach and my contacts book share one history, so a conversation gets logged once.",
      "These two are small databases on my own computer. Notes, lists and logs are still plain text files.",
      "Cockpit moved from my laptop to the computer at home, so it works with the laptop shut. Both databases are backed up every night, and I tested a full restore.",
    ],
  },
  {
    date: "2026-12-23",
    summary: "I say it or photograph it, and it lands in the right place: expenses, meals, contacts, calendar.",
    phase: "Phone",
    title: "The phone chat learned to do most of what the desk does",
    items: [
      "Built a page for my phone with my list for today, the working doc and a chat.",
      "The chat now logs expenses, health, conversations and outreach, and creates calendar invites, all from a plain sentence.",
      "It reads photos: a receipt, a business card, a plate of food.",
      "It understands \"undo that\".",
    ],
  },
  {
    date: "2026-12-14",
    summary: "Every to-do has to feed one of seven areas, and a map shows which ones are being neglected.",
    milestone: "map",
    phase: "Life areas",
    title: "Seven life areas, and a map of where the time goes",
    items: [
      "Added Friends as the seventh life area. It has a floor instead of a goal: one catch-up a week.",
      "Every to-do now starts with a tag, and every tag leads to one of the seven areas. The screen refuses an item without one.",
      "The to-do list is arranged by life area. It now holds anything I need to do, people included; the conversations file is only for threads waiting on a reply.",
      "A new Map shows a card per area: its goal, what got done in seven days, and what is still open.",
      "Four of the areas now have a number measured against a goal, and the weekly review opens on the same seven areas.",
    ],
    readMore: [PART12],
  },
  {
    date: "2026-12-08",
    summary: "What the AI knows how to do now has its own folder, and both computers load every skill in it.",
    milestone: "tools",
    phase: "Skills",
    title: "Skills get their own shelf",
    items: [
      "Added skills as a part of the system, next to context and routines. A routine is a job that runs on a schedule; a skill is know-how the AI picks up whenever a task needs it.",
      "Each skill is a small folder of instructions and scripts, with an index of what it does and which computer can run it.",
      "The folder syncs every five minutes, and the laptop and the computer at home both load every skill in it.",
      "The first two: making short map videos from a voiceover, and turning a slide deck into a web page.",
      "The phone bots still run only the commands I approved. A skill reaches them only when it is wrapped in one.",
    ],
    readMore: [PART11],
  },
  {
    date: "2026-12-08",
    summary: "A small free model on the spare computer reads statements and notes privately. It suggests; it never touches the numbers.",
    milestone: "home",
    phase: "Second AI",
    title: "A second AI, running at home next to Claude",
    items: [
      "Added a second, smaller AI (Qwen) that runs on the computer at home, next to Claude, for private and repetitive work. Statements and notes never leave the house.",
      "Every card statement is now checked against the bank's own totals before anything is sent. If the sums differ by a rupee, nothing goes out and I get an alert.",
      "When a new shop or payee appears, the home AI suggests a category from names alone. It counts only after I accept it, and then it becomes a fixed rule.",
      "My notes can now be searched by meaning, privately on the same computer.",
      "Redrew the two diagrams on this page as engravings.",
    ],
    readMore: [PART10],
  },
  {
    date: "2026-12-05",
    summary: "Which agents need me, which are working, which have gone quiet, and one click to jump to any of them.",
    milestone: "grid",
    phase: "Many agents",
    title: "One screen for every agent running in parallel",
    items: [
      "Built a page that shows the day's list next to every AI agent that is running: the ones that need me, the ones working, and the ones gone quiet.",
      "Clicking a card brings that agent's window to the front. A new agent, or one started from a to-do, is one click.",
      "Card titles follow what each agent is doing now, renamed by a small model as the work drifts.",
      "Short replies and permission answers can be given from the card, also from my phone. Two agents editing the same file get a warning.",
      "Closing an agent from the page runs the end-of-session routine first, so it logs its own work before it closes.",
    ],
    readMore: [PART9],
  },
  {
    date: "2026-11-20",
    summary: "Messages from my phone, my list on it at 7 every morning, and the day closing itself at midnight.",
    milestone: "phone",
    phase: "Away from the desk",
    title: "The system moved onto a computer that stays on, and onto my phone",
    items: [
      "Moved onto a spare computer at home that never switches off.",
      "Added a chat window on my phone: I type or dictate and it works on the same files. It cannot send email; anything for other people comes back as a draft.",
      "New sessions open on my handwritten list only. The long agenda loads when I ask.",
      "Each morning at 7 my list reaches my phone. Each night at five to midnight the day closes itself: ticked items logged, a one-screen summary written, my reflection added.",
      "Wrote a setup script and a recovery checklist, so it can be rebuilt on another computer.",
    ],
    readMore: [PART6],
  },
  {
    date: "2026-07-11",
    summary: "A 6:30 morning briefing, decisions that come with a recommended default, and upkeep that runs without me.",
    milestone: "loop",
    phase: "Architecture",
    title: "One clock became several loops",
    items: [
      "Replaced the single trigger, me opening a session, with separate loops: day, fortnightly review, decisions, and upkeep that runs without me.",
      "A 6:30 morning run reads everything and writes a briefing of the changes it would make, without making them.",
      "Open decisions now carry a recommended default, at most two a day.",
      "Re-dated 36 stale follow-ups with a slipped counter instead of archiving them, and started a mistakes log.",
    ],
    readMore: [PART5],
  },
  {
    date: "2026-07-02",
    summary: "The system described as four swappable layers instead of three tools.",
    phase: "Design",
    title: "Named the layers, not the tools",
    items: [
      "Reframed the whole system from three named tools into four swappable layers: memory (the shared read-write surface, split into long-term context and working RAM), the model, the interface, and dictation. The tool in each slot is just the current pick; the architecture is indifferent to which.",
      "Named dictation as its own layer at last. Voice was called out everywhere as 'by voice' but the thing that makes it true, the dictation tool that turns speech into text the model acts on, was never named. It is now.",
      "Relabelled the two memory tiers on the overview diagram (long-term memory and working memory) so the shape matches the language.",
    ],
    readMore: [PART4],
  },
  {
    date: "2026-06-24",
    summary: "Done means checked live, not just shipped. This public overview went up.",
    phase: "Discipline",
    title: "Done means verified, not pushed",
    items: [
      "Tightened the definition of done: shipping something is not finished until the result is checked live, not just sent. Added after a silent build failure let a 'shipped to production' claim sit false for a day.",
      "Built this public overview and changelog of the system itself, with two diagrams of how it works.",
    ],
  },
  {
    date: "2026-06-23",
    summary: "The first install for someone else, shaped by interviewing them.",
    milestone: "handoff",
    phase: "Milestone",
    title: "Handed the system to someone else",
    items: [
      "The first install for someone who is not me, which is the real test of whether it is a method or just my personal habit.",
      "Did it as an interview, not a copy: learned how they actually work, then shaped the same skeleton to fit, a different messy inbox, a different set of projects, a nudge default tuned to what they drop.",
      "Gap-analysed what their first version was missing against mine (the accountability layer, automatic backup, the Monday refill) and deliberately held those for a second pass.",
      "Wrote the whole thing up as a three-part series: the build, a month in, and the handoff.",
    ],
    readMore: [PART3],
  },
  {
    date: "2026-06-17",
    summary: "Card statements reconciled every month, line by line.",
    phase: "Routines",
    title: "Monthly reconciliation routine",
    items: [
      "A written routine that reads each card statement, splits every line business versus personal, reconciles against known expenses, and runs four passes: recurring subscriptions, category trends, unknown charges, and big-ticket items.",
      "Wired into the email triage so a statement landing in the inbox is picked up and handed off on its own.",
    ],
  },
  {
    date: "2026-06-15",
    summary: "The inbox gets swept and the replies I owe get drafted. It never sends.",
    phase: "Routines",
    title: "Email triage routine",
    items: [
      "At each session start it sweeps the inbox, pulls out the actions, updates the right contact and conversation records, drafts the replies I owe into the working doc, and labels each message handled so nothing is processed twice.",
      "One hard guardrail, written into the rulebook: it drafts, it never sends.",
    ],
    readMore: [PART2],
  },
  {
    date: "2026-06-11",
    summary: "Routine work got much cheaper per session.",
    phase: "Infrastructure",
    title: "Cheaper sessions",
    items: [
      "Wired a context-engineering tool into the agent through a hook, cutting the token cost of routine operations sharply so longer working sessions stay cheap.",
    ],
  },
  {
    date: "2026-06-05",
    summary: "A writing guide every published piece is checked against, and a live agenda dashboard.",
    phase: "Discipline",
    title: "A writing guide and a live dashboard",
    items: [
      "Added a writing guide: a long list of the tells that make text read like a machine wrote it. Everything I publish is now checked against it, automatically and on demand.",
      "Built a local dashboard that reads the to-dos and conversations and renders the day's agenda in the browser, refreshing on its own and starting itself on login, for a glance without opening a session.",
    ],
    readMore: [PART2],
  },
  {
    date: "2026-06-03",
    summary: "Notes I scribble between sessions get filed where they belong.",
    phase: "Discipline",
    title: "The triage pass",
    items: [
      "Added a triage pass to both the session-start and session-end checklists: the agent reads the notes I scribble into files between sessions (delegated, done, parked) and files each one where it belongs before it builds the agenda.",
      "It immediately started earning its keep, catching tasks marked obsolete, moving stalled items to the backlog with a trigger for when to revisit, and reconciling annotations across the to-dos and conversations.",
    ],
  },
  {
    date: "2026-06-01",
    summary: "Work gets logged the moment it's done, not at the end of the day.",
    phase: "Design",
    title: "A self-review and a logging rule",
    items: [
      "Made the done log immediate: a finished item is written the moment it is done, as the outcome rather than the file change, because context can compact mid-session and erase the morning's work.",
      "Wrote a full assessment of the system into its design doc: the six things genuinely working (the two-layer split, the four-state people file, nudge dates, typed relationships, the session model, structured contact files) set against six structural problems still worth solving.",
    ],
  },
  {
    date: "2026-05-31",
    summary: "Typed links between people: who knows whom, who works with whom, who can introduce me to whom.",
    milestone: "users",
    phase: "Contacts",
    title: "Contacts became a queryable network",
    items: [
      "Added a typed relationships block to every contact file, 40-plus at the time: who introduced whom, who works with whom, who can introduce me to whom, who shares an org or a community. The network is now answerable by query instead of by memory.",
      "Borrowed from Garry Tan's GBrain: prose descriptions of who knows whom are invisible to a query, typed edges are not.",
      "Documented the schema in the rulebook so every new contact file carries the block automatically.",
      "Added the 'to reply' state to the people file, finishing the four-state shape: reaching out now, owe a reply, waiting on them, not yet contacted.",
      "Stood up a standalone design doc for the system, and parked GBrain's graph traversal as a thing to revisit once the contact files cross a few hundred.",
    ],
    readMore: [PART2],
  },
  {
    date: "2026-05-30",
    summary: "Every person I'm waiting on got a nudge date, and a weekly pull keeps the queue moving.",
    phase: "People",
    title: "The people layer and its cadence",
    items: [
      "Built the delegation file: a checklist of what is handed to whom and by when, no narrative.",
      "Restructured the daily flow, pulling the last people-items out of the to-do list (the old waiting and follow-up sections were deleted) and putting a nudge date on every one of the fifteen items I was waiting on.",
      "Added a weekly pull to the queue and a Monday refill prompt, so the list of people to contact does not rot into a graveyard.",
      "Fixed the session-start agenda to read the real day and time, which had been getting the day of the week wrong.",
      "Wrote the daily-files rules into the rulebook so each file's one job is explicit.",
    ],
    readMore: [PART2],
  },
  {
    date: "2026-05-29",
    summary: "A first setup guide, written for someone other than me.",
    phase: "Sharing",
    title: "First attempt to document it for others",
    items: [
      "Wrote a full setup guide for the system and shared it, the first sign it might transfer to someone else.",
      "Carved out a dedicated improvements backlog for OS design work, kept separate from real tasks, and captured the delegation file as the next thing to build.",
      "Applied the same pattern sideways: stood up a small sibling ops repo for a podcast, where pushing a transcript triggers automatic content generation through CI.",
    ],
    readMore: [PART3],
  },
  {
    date: "2026-05-28",
    summary: "The review runs on real cashflow figures, not on how the week felt.",
    phase: "Accountability",
    title: "Numbers, not feelings",
    items: [
      "Documented a hard cashflow baseline against the goal in the review doc, so the fortnightly review runs on real figures rather than a sense of how the week went.",
    ],
  },
  {
    date: "2026-05-27",
    summary: "Each session opens with yesterday's summary, so I start already oriented.",
    phase: "Cadence",
    title: "The daily summary and the CRM",
    items: [
      "Created the daily summary as a new file: one narrative paragraph per project, and made the session open by writing yesterday's summary first, so I start already oriented.",
      "Declared the contact system the CRM: individual files, the index, and the communities map together do the job, no separate tool.",
      "Added calendar guardrails to the rulebook, and started sequencing dependent to-dos explicitly so a blocked item shows what it is waiting on.",
    ],
  },
  {
    date: "2026-05-26",
    summary: "A backlog of phone contacts turned into contact files, by voice.",
    phase: "Contacts",
    title: "A pipeline for the contact backlog",
    items: [
      "Loaded the full phone-contact export into a working sheet with structured columns and a freeform comment field, then set up a voice-driven workflow: scroll, dictate row numbers and notes in batches, and the agent turns the output into proper contact files.",
    ],
  },
  {
    date: "2026-05-23",
    summary: "People-facing actions split from my own to-dos for the first time.",
    milestone: "list",
    phase: "Foundations",
    title: "People split from tasks",
    items: [
      "Renamed the catch-all file to a dedicated conversations file and restructured the to-dos, separating people-facing actions from my own work for the first time.",
      "Added a rule to verify any name against the full contact export before creating a new contact file, locked into both the rulebook and memory.",
      "Created focused rulebooks for each of the six areas, all on absolute paths, so a working session can start from anywhere.",
    ],
  },
  {
    date: "2026-05-21",
    summary: "The first hard rules: who the agent may email, and how it books calendar events.",
    phase: "Guardrails",
    title: "Hard rules and the first index",
    items: [
      "Email allowlist: the agent can only send to approved addresses, and anything else needs explicit approval.",
      "Calendar rule: every event the agent creates leaves attendees able to edit it.",
      "Built the top-level navigation index for the whole system, and a context file for each of seven properties so that side of life reads the same way as the projects.",
    ],
  },
  {
    date: "2026-05-20",
    summary: "Every session ends by updating the files it touched, and the whole thing backs up to GitHub.",
    phase: "Foundations",
    title: "The session loop, backup, and profile",
    items: [
      "Worked out how context and to-dos should be captured: a context file per project, a separate operational folder for the day, a session-end hook that updates every touched file, and a backup of the whole thing to GitHub.",
      "Added a README explaining the structure and the session flow, and a personal profile file holding the durable facts (background, which email to send from in which context, handles, location).",
      "Wrote the deployment and git practices into the orientation doc: pull first, the deploy workflow, the repo map, the naming convention for pushes.",
    ],
    readMore: [PART1],
  },
  {
    date: "2026-05-19",
    summary: "Three plain tools: markdown files in Obsidian, Claude Code, and the terminal. Folders for six life goals.",
    milestone: "layers",
    phase: "Foundations",
    title: "Day one",
    items: [
      "Settled on three plain tools and never left them: an Obsidian vault of markdown files, Claude Code as the agent that reads and writes it, and the terminal it all runs in. No custom app, nothing to lock into.",
      "Restructured everything into folders mapped to six life goals, with each project nested under the goal it serves and code repos separated from plain content.",
      "Renamed the Obsidian vault and set up the accounting folder, the first pieces of the reference layer.",
      "Ran a catch-up review covering the previous five months and added a metrics layer to the review template, so future reviews would have numbers to stand on.",
      "Wrote about it publicly for the first time, which is what eventually turned a private habit into something worth handing over.",
    ],
    readMore: [PART1],
  },
  {
    date: "before",
    summary: "The fortnightly review came first. Everything else was built to feed it.",
    milestone: "calendar",
    phase: "Origins",
    title: "The practice that came first",
    items: [
      "Before any of the folders existed, there was a fortnightly review: what moved, what did not, and an honest assessment of why. The whole system was eventually built to feed that one habit, and to make it impossible to lie to.",
    ],
    readMore: [PART1],
  },
];

// The series in order, with publish dates, for the timeline.
export const SERIES = [
  { n: 1, date: "2026-05-19", ...PART1 },
  { n: 2, date: "2026-06-22", ...PART2 },
  { n: 3, date: "2026-06-23", ...PART3 },
  { n: 4, date: "2026-07-02", ...PART4 },
  { n: 5, date: "2026-07-11", ...PART5 },
  { n: 6, date: "2026-11-20", ...PART6 },
  { n: 7, date: "2026-11-21", label: "How to Run Your Own AI Assistant on WhatsApp for Free", href: "/blog/how-to-run-your-own-ai-assistant-on-whatsapp-for-free" },
  { n: 8, date: "2026-11-23", label: "Neat Books and a Real Financial Plan, Without Learning Accounting", href: "/blog/neat-books-and-a-real-financial-plan-without-learning-accounting" },
  { n: 9, date: "2026-12-05", ...PART9 },
  { n: 10, date: "2026-12-08", ...PART10 },
  { n: 11, date: "2026-12-08", ...PART11 },
  { n: 12, date: "2026-12-26", ...PART12 },
];
