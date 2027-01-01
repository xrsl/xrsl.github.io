---
date: 2027-01-01
categories: [Terminal]
---

# mise, without the leftovers

[mise](https://mise.jdx.dev) changed how I set up a machine. One file lists almost every command-line tool I use, whether it comes from GitHub, npm or Go. On a new machine, one command installs them all. I no longer look up how to install anything.

`m` is my wrapper around it: the things I do most, in fewer keystrokes, with nothing left behind.

<!-- more -->

```sh
m up              # pull my dotfiles, install, upgrade everything, clean
m up delta        # upgrade one tool, then clean
m add codex       # install a tool and save it to my config
m add codex mac   # the same, on macOS only
m rm codex        # remove the tool, its versions, cache and lock entry
m x codex         # run a tool once, without adding it
m q pager         # find a tool by what it does
m ls              # anything else goes straight to mise
```

**`m up`** also removes what mise leaves behind: old versions, unfinished downloads, and tools I removed on another machine.

**`m add`** and **`m rm`** save the change to my dotfiles. The next `m up` on another machine applies it there.

**`m q`** searches descriptions, not only names, so `m q pager` finds [delta](https://github.com/dandavison/delta).

!!! warning "Check the disk first"

    `m up` refuses to start with less than 3 GB free. If the disk fills up halfway, the old versions can be gone before the new ones are in place.

It is one zsh function. [Read the source](https://github.com/xrsl/dotfiles/blob/main/private_dot_config/zsh/functions/m), or ask your agent to get it. (1)
{ .annotate }

1.  Paste this into your coding agent:

    ```text
    Read https://raw.githubusercontent.com/xrsl/dotfiles/main/private_dot_config/zsh/functions/m
    It is a zsh function that wraps mise. Explain what it does and which tools it needs.
    Then adapt it to my machine and my dotfiles, and show me the result before you install anything.
    ```
