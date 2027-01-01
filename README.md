# xrsl.github.io

My personal site: notes to self on AI agents, developer tools and the terminal.
Built with [Zensical](https://zensical.org) and deployed to <https://xrsl.github.io> on every push to `main`.

```sh
just docs     # preview, drafts included
just ci       # every check, then a strict build
```

## Writing a note

Write one when someone asks "how did you do that?", or when you explain the same thing twice.

1. Run `/note <topic>` in Claude Code. It writes a draft to `docs/notes/posts/`.
2. Correct it. Ask only: is it true, and would it have saved me time?
3. Run `just docs ready <slug>`. It removes `draft: true`, sets today's date, refreshes the homepage and runs `just ci`. If a check fails, the note stays a draft.
4. Commit and merge to `main`, which publishes it. The note is done.
5. Optional: send the link to one colleague. If it lands well, share it on LinkedIn.

Notes are 100 to 200 words. Drafts stay off the site, but this repository is public, so a pushed draft can be read on GitHub.
