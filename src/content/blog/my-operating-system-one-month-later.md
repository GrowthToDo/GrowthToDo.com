---
title: "My Operating System, One Month Later"
description: "I shipped V1 of my operating system a month ago and said I would write more as it evolved. A month of daily use showed me the one thing V1 got wrong, and a handful of things it was missing."
pubDate: "Jun 22 2026"
heroImage: "/images/blog/founderos-02-hero.jpg"
---

**An eleven-part series on building a personal operating system:**

1. [My New Operating System for Work](/blog/my-new-operating-system-for-work)
2. **My Operating System, One Month Later** (this post)
3. [The Real Test of a System Is Handing It to Someone Else](/blog/the-real-test-of-a-system-is-handing-it-to-someone-else)
4. [The System Is Not Its Tools](/blog/the-system-is-not-its-tools)
5. [An Audit of My Follow-Up Pipeline Found 55% Was Overdue](/blog/an-audit-of-my-follow-up-pipeline-found-55-was-overdue)
6. [My Operating System Now Closes the Day Without Me](/blog/my-operating-system-now-closes-the-day-without-me)
7. [How to Run Your Own AI Assistant on WhatsApp for Free](/blog/how-to-run-your-own-ai-assistant-on-whatsapp-for-free)
8. [Neat Books and a Real Financial Plan, Without Learning Accounting](/blog/neat-books-and-a-real-financial-plan-without-learning-accounting)
9. [One Screen for All My AI Agents](/blog/one-screen-for-all-my-ai-agents)
10. [My System No Longer Runs on Claude Alone](/blog/my-system-no-longer-runs-on-claude-alone)
11. [Teaching My System a New Skill](/blog/teaching-my-system-a-new-skill)

The system is live and still changing: see the [FounderOS overview](/founder-os) and its [changelog](/founder-os/changelog).

---

A month ago I [shipped V1 of my operating system](/blog/my-new-operating-system-for-work) and said I would keep writing [as it evolved](/founder-os/changelog). This is that update.

V1 was a guess at what I needed. A month of running it every day turned the guess into evidence. Most of the changes traced back to one realisation I could not have reached without living in the thing first: the system was good at my work and blind to my people.

## The thing V1 got wrong: people are not tasks

V1 had three files for work: a to-do list, a working doc, and a done tracker. They captured what I produce alone, and they captured it well. They had nowhere to put the work that runs through another person.

So a reply I owed someone went into the to-do list as one line, sat among forty others, and quietly died. The pattern was consistent and expensive. Work I produce alone gets done, because it is visible and it is mine to finish. Work that waits on me getting back to a person stays invisible until they chase me or the opportunity closes. That second kind is where the real cost sits, because what you lose is a relationship or a deal, not a checkbox.

So people got their own layer: a single file, separate from my to-dos, holding everyone I am in motion with. It has four states, ordered by heat:

- Now: who I am actively reaching out to, capped at three to five so it stays a focus list rather than a backlog. One person, one action.
- To Reply: the ball is in my court. They reached out, or I committed to respond, and I have not yet.
- In Flight: I have reached out and I am waiting on them.
- Queue: people I have not contacted yet.

Every item in To Reply and In Flight ends with a nudge date. When that date passes without movement, the item surfaces at the top of the next morning's agenda, flagged as overdue. Nothing involving a person lives in a to-do list anymore, and nothing I am waiting on can slide past its date without the system putting it back in front of me.

This one change closed the biggest leak in how I work.

## Contacts became a network, not a list

Once people had a home, each one became their own file with the same fields every time: who they are, their company and role, the projects they touch, the current status, the next action, the history, and their phone and email. Every file has a matching row in an index, so the list stays complete and I can find anyone in a second.

Then I added the part that changed what the system is for. Each file carries a block of typed relationships to other people: who introduced us, who they work with, who they can introduce me to, who shares an organisation or a community with them. I took the idea from Garry Tan's GBrain, his AI memory system, where the edges between people are treated as carefully as the people.

That turns a contact list into a graph I can query. I can ask who can get me a warm introduction to a particular company, and the answer comes from walking the relationships rather than straining my memory. For someone whose work runs almost entirely on relationships, that is the difference between a directory and an actual map.

## I taught it routines

Some jobs repeat on a fixed shape: triaging the inbox, reconciling expenses, the weekly review. Re-explaining them every time was its own tax.

So each one is written down once as a routine with three parts: the ordered steps, the files it reads and writes, and the guardrails for what it must never do. My email triage routine sweeps every unprocessed message in the inbox, pulls out the actions, updates the right contact and conversation entries, drafts the replies I owe into the top of my working doc, and labels each message handled so it is never processed twice. One hard guardrail: it drafts, it never sends. I read the digest and approve. I review the output, I do not rebuild the procedure.

## The small disciplines that compounded

A handful of smaller additions did more than their size suggested.

A daily summary the agent writes from the done tracker at the start of each session, so I open the day already knowing what moved yesterday. A triage pass that reads the notes I scribble into files between sessions, the "delegated to him", "done", "parked" scrawls, and files each one where it belongs before building the agenda. A delegation file kept as a flat checklist: what I handed over, to whom, due when, and nothing else. And a rule to log to the done tracker the moment a thing is finished, written as the outcome rather than the file change, "replied to her questions" instead of "edited three files", because context can compact mid-session and wipe out the memory of what I did that morning.

Everything I publish gets checked against a writing guide, a long list of the tells that make text read like a machine wrote it. This post went through it.

## What the month actually taught me

The method is the point. V1 was my best guess at the shape. Daily use was the test that told me where the guess was wrong, and once a gap was visible, closing it took minutes rather than a redesign. The system improved not because I scheduled time to improve it, but because living in it surfaced the next fix on its own.

A system you actually live in will tell you what it is missing. The harder question was whether any of this held for someone who is not me. That is [part three](/blog/the-real-test-of-a-system-is-handing-it-to-someone-else).
