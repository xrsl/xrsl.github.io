---
icon: lucide/square-terminal
---

# Rex

[Rex](https://www.superlogical.com/rex) is my terminal and my multiplexer. It replaced Ghostty and Herdr in one.

I run several coding agents at once, each in its own tab. The `rex` command can open tabs, split panes and read what is on screen, so an agent can do that too:

```text
rex run -- just ci        # run a command in a new tab
rex split -- lazygit      # run it beside this pane
rex capture               # print the screen and scrollback
rex -S studio ls          # list the sessions on another machine
```

## The keys I added

The config file is Lua, so a key can run a small program.

| Key             | What it does                                              |
| --------------- | --------------------------------------------------------- |
| ++alt+tab++     | Jump to the previous session, like switching apps         |
| ++cmd+shift+o++ | List the file paths on screen and open one in a split     |
| ++ctrl+cmd+o++  | Annotate the agent's last reply and send my comments back |

The second one suits agents. They name the files they changed, and I open one without copying its path.

The keys live in my `init.lua`. [Read the source](https://github.com/xrsl/dotfiles/blob/main/private_dot_config/rex/init.lua), or ask your agent to get it. (1)
{ .annotate }

1.  Paste this into your coding agent:

    ```text
    Read https://raw.githubusercontent.com/xrsl/dotfiles/main/private_dot_config/rex/init.lua
    It is a config file for the Rex terminal. Explain what each key does and which tools it needs.
    Then adapt the keys I choose to my machine, and show me the result before you change anything.
    ```
