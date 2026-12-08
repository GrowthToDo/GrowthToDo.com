---
title: "My System No Longer Runs on Claude Alone"
description: "My operating system has run on one AI in the cloud since day one. Now a second, smaller AI runs on a computer in my house, for the private and repetitive work."
pubDate: "Dec 8 2026"
heroImage: "/images/blog/founderos-10-hero.jpg"
hidden: true
---

Since the first day, my system has run on one AI: Claude, which lives in the cloud. This week it got a second one, and this one lives in my house.

It runs on the spare computer at home that already keeps the system going overnight. It is a small, free model called Qwen, and it runs on that computer's old gaming graphics card. Setting it up took one evening.

## Why a second AI

Privacy, mostly. Some things I would rather not send anywhere: bank statements, card spends, my own notes. A model at home can read them without anything leaving the building.

It also costs nothing to use, so it can do small, repetitive jobs all day without me thinking about it.

## What it does

Two jobs so far.

When a new shop or payee appears on a card or bank statement, it suggests a category. Zepto becomes groceries.

It also searches my notes by meaning. I ask "what did I decide about pricing" and it finds the note even when I wrote it in different words.

## What it is not

It is small. Next to Claude it is slower and makes more mistakes: about one category guess in five is wrong. So it never gets the final say. A suggestion counts only after I accept it, and it never sees or produces a number. Plain code reads the statements and checks every total against the bank's own figure. The first check found a credit of ₹15.53 that the bank counts in its summary but never lists.

Claude still does the thinking and the writing. The home model does the private, repetitive work.

It only works because my notes are plain files. A model from a different company could read them on its first day, with no login and no API key. This is what Steph Ango ([kepano](https://x.com/kepano)), who runs Obsidian, calls [file over app](https://stephango.com/file-over-app), and what he means by real interoperability in [Interoperable Context](https://interoperable.md/) ([his post](https://x.com/kepano/status/2130033730664452365)): it needs no one's permission.

## Where to start

You do not need special hardware to try this. Free tools like [Ollama](https://ollama.com) run small models on most laptops. Pick one job that involves data you would rather keep at home, and give it that.
