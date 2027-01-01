---
date: 2027-01-01
categories: [Terminal]
---

# Upgrade tools without the leftovers

!!! tip "Note to self"

    Clean up in the same command that upgrades.

I install almost every command-line tool with [mise](https://mise.jdx.dev). Upgrading is easy. What stays behind is the problem: old versions, downloads that never finished, and tools I already removed on another machine.

<!-- more -->

I wrapped mise in one short command, `m`:

```sh
m up              # pull my dotfiles, install, upgrade everything, clean
m up delta        # upgrade one tool, then clean
m add viddy mac   # add a tool, on macOS only
m rm viddy        # remove the tool, its versions, cache and lock entry
```

`m up` leaves only what my config asks for. A version that is still running stays until the next `m up`.

!!! warning "Check the disk first"

    `m up` refuses to start with less than 3 GB of free disk space. If the disk fills up halfway through, the old versions can be gone before the new ones are in place.

`m add` and `m rm` save the change to my dotfiles, so the next `m up` on another machine applies it there too.

It is one zsh function. Anything it does not know goes straight to mise: [read the source](https://github.com/xrsl/dotfiles/blob/main/private_dot_config/zsh/functions/m).
