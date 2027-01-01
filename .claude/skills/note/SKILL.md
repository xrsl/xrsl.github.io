---
name: note
description: Draft a short note for Resul's public site from his real code or configuration. Use when he types `/note <topic>` or asks to write a note about something he built or uses.
---

# Note

Draft one small, true, useful note to self: what Resul wants to find again in six months. Resul corrects it and decides whether it goes live.

## 1. Find the source

Look for the topic in his dotfiles (`chezmoi source-path`, or <https://github.com/xrsl/dotfiles>) or in the repository he names.
Read the code itself, not only its README.

If you cannot find the topic, say where you looked and stop. Do not create a file.

## 2. Write the draft

If the current branch is `main`, create a worktree first: `wt switch --create note-<slug>`, and work there.

Create `docs/notes/posts/<slug>.md`. Do not overwrite a note that exists.

```markdown
---
date: YYYY-MM-DD
categories: [Agents]
draft: true
---

# Title that states the benefit

The problem, in one or two sentences.

<!-- more -->

What he does about it, real output, and a link to the source.
```

- **Length:** 100 to 200 words, not counting code blocks. One trick per note.
- **Boxes:** none by default. Add one only when the reader would lose something by missing it, such as a `warning` for a trap that costs data or time. Never use a box to repeat what the text says, and never open with one.
- **Source:** when the note links to a script, offer a prompt with it, behind a `+`. Copy the form at the end of `docs/notes/posts/mise-without-leftovers.md`: "[Read the source](…), or ask your agent to get it. (1)", with the prompt as annotation 1.
- **Links:** link every tool to its home page the first time, and put the link on its name, not on "here".
- **Category:** exactly one, `Agents` or `Terminal`. Propose a new one only if neither fits.
- **Output:** run the command and paste what it prints. Never invent output. Say so if you shortened it or used sample numbers.
- **Voice:** first person, claim first, short sentences, real numbers. No "Let me be honest", no "Key takeaways", no emoji headings.
- **Facts about Resul:** never invent an anecdote, an opinion or a reason. Ask, or leave it out.

## 3. Check what it reveals

This repository is public, so a pushed draft is public too. The note and every file it links to must contain no:

- client names, or names of colleagues
- internal hostnames, secret paths or cloud resource IDs
- company numbers that are not already published

If the linked file fails this check, leave the link out and say why.
Write lessons from work in general terms.

## 4. Hand it over

Run `just ci`. Then give Resul:

1. the path to the draft
2. every claim you could not verify from the source
3. two questions: Is it true? Would it have saved you time?

Never remove `draft: true`, commit, push, merge or post. Those are his steps.

## Publishing, for Resul

1. Run `just docs ready <slug>`. It removes `draft: true`, sets the date, refreshes the homepage and runs `just ci`.
2. Commit and merge to `main`. The note is done.
3. Optional: send the link to one colleague.
