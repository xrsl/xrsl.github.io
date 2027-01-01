---
date: 2027-01-01
categories: [Agents]
---

# A status line that shows what matters

!!! tip "Note to self"

    Reply while the cache is warm.

Claude Code can run a script and show its output under the prompt. Mine answers two questions: how full is the context, and what will the next message cost?

<!-- more -->

```text
Opus 5.5 High ctx:84k/200k │ on main ?
● Warm 42m │ CR:$0.02 CW:$0.67 │ ◉ 94% ↩ $0.08 ≡ $0.31
```

Those are sample numbers, and I left out a few fields.

The second row is the one I use most. `Warm 42m` means the prompt cache lasts another 42 minutes. `CR` is the price of re-reading the conversation from the cache. `CW` is the price of writing it again once the cache has expired.

In this sample that is 2 cents against 67. It is the same conversation; the difference is whether I reply before the cache expires.

The rest of the row is the cache hit rate, the cost of the last turn and the cost of the session.

Claude Code passes the script JSON with the model, context and cache state. The prices are a small table in the script, so I have to update them when models change.
