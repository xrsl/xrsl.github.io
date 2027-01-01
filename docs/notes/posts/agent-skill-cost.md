---
date: 2027-01-01
categories: [Agents]
---

# Know what each agent skill costs you

An installed skill is never free. Its name and description go into the agent's context on every turn, whether you use the skill or not. The full text loads only when the agent picks it.

<!-- more -->

So I list my skills by what they cost:

```text
$ skl ls
skills   6 skills · Claude 536/turn · other agents 427/turn · 17k if all load

yours · upstream   343/turn
  asd-ste100-skill    120 ████        4.0k    all
  herdr                83 ██▊         3.7k    all
  hunk-review          79 ██▋         3.5k    all
  pr-composer          61 ██          1.8k    all
```

The first number is tokens on every turn. The second is tokens when the skill loads. Output shortened.

`skl ls` warns me at three limits: one description over 200 tokens, one skill over 5,000 when loaded, or all of Claude's descriptions over 4,000 together. Plugin skills are not counted.

`skl add` prints the same line for a new skill, so I see the price as I install it. `skl rm` prints how many tokens I got back.

It is a zsh function around [skillshare](https://github.com/runkids/skillshare), which does the measuring. [Read the source](https://github.com/xrsl/dotfiles/blob/main/private_dot_config/zsh/functions/skl), or ask your agent to get it. (1)
{ .annotate }

1.  Paste this into your coding agent:

    ```text
    Read https://raw.githubusercontent.com/xrsl/dotfiles/main/private_dot_config/zsh/functions/skl
    It is a zsh function that wraps skillshare. Explain what it does and which tools it needs.
    Then adapt it to my machine and my dotfiles, and show me the result before you install anything.
    ```
