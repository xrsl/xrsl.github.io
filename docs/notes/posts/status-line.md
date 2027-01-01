---
date: 2027-01-01
categories: [Agents]
---

# A status line that shows what matters

Claude Code can run a script and show its output under the prompt. Mine answers two questions: how full is the context, and what will the next message cost?

<!-- more -->

<figure class="tx-term">
<pre><span class="tx-cyan">Opus 5.6</span> <span class="tx-green">High</span> ctx:80k/200k ✎ 18k <svg class="tx-glyph" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M128 96V80c0-44.2 86-80 192-80s192 35.8 192 80v16c0 30.6-41.3 57.2-102 70.7-2.4-2.8-4.9-5.5-7.4-8-15.5-15.3-35.5-26.9-56.4-35.5-41.9-17.5-96.5-27.1-154.2-27.1-21.9 0-43.3 1.4-63.8 4.1-.2-1.3-.2-2.7-.2-4.1zm304 257v-46.2c15.1-3.9 29.3-8.5 42.2-13.9 13.2-5.5 26.1-12.2 37.8-20.3V288c0 26.8-31.5 50.5-80 65m0-96v-33c0-4.5-.4-8.8-1-13 15.5-3.9 30-8.6 43.2-14.2s26.1-12.2 37.8-20.3v15.4c0 26.8-31.5 50.5-80 65zM0 240v-16c0-44.2 86-80 192-80s192 35.8 192 80v16c0 44.2-86 80-192 80S0 284.2 0 240m384 96c0 44.2-86 80-192 80S0 380.2 0 336v-15.4c11.6 8.1 24.5 14.7 37.8 20.3C79.7 358.4 134.3 368 192 368s112.3-9.7 154.2-27.1c13.2-5.5 26.1-12.2 37.8-20.3zm0 80.6V432c0 44.2-86 80-192 80S0 476.2 0 432v-15.4c11.6 8.1 24.5 14.7 37.8 20.3C79.7 454.4 134.3 464 192 464s112.3-9.7 154.2-27.1c13.2-5.5 26.1-12.2 37.8-20.3"/></svg> 2.1M │ <span class="tx-purple">on <svg class="tx-glyph" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><path d="M9.5 3.25a2.25 2.25 0 1 1 3 2.122V6A2.5 2.5 0 0 1 10 8.5H6a1 1 0 0 0-1 1v1.128a2.251 2.251 0 1 1-1.5 0V5.372a2.25 2.25 0 1 1 1.5 0v1.836A2.5 2.5 0 0 1 6 7h4a1 1 0 0 0 1-1v-.628A2.25 2.25 0 0 1 9.5 3.25m-6 0a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0m8.25-.75a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5M4.25 12a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5"/></svg> main</span> <span class="tx-yellow">! ?</span> <span class="tx-green">+128</span> <span class="tx-red">−41</span> │ <span class="tx-dim tx-id">7c1f0a52-3b9e-4d68-a4f7-e05d92b81c36</span>
<span class="tx-mint">● Warm 42m</span> <svg class="tx-glyph" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M32 0C14.3 0 0 14.3 0 32s14.3 32 32 32v11c0 42.4 16.9 83.1 46.9 113.1l67.9 67.9-67.9 67.9C48.9 353.9 32 394.6 32 437v11c-17.7 0-32 14.3-32 32s14.3 32 32 32h320c17.7 0 32-14.3 32-32s-14.3-32-32-32v-11c0-42.4-16.9-83.1-46.9-113.1L237.2 256l67.9-67.9c30-30 46.9-70.7 46.9-113.1V64c17.7 0 32-14.3 32-32S369.7 0 352 0zm64 75V64h192v11c0 19-5.6 37.4-16 53H112c-10.3-15.6-16-34-16-53m16 309c3.5-5.3 7.6-10.3 12.1-14.9l67.9-67.9 67.9 67.9c4.6 4.6 8.6 9.6 12.2 14.9z"/></svg> 1h12m │ <span class="tx-read">CR:$0.02</span> <span class="tx-write">CW:$0.64</span> │ <b>↵</b> 6 <b>⇵</b> 43 <b>⚒</b> 37 ◉ 96% ↩ $0.21 ≡ $1.43</pre>
</figure>

Real output, made-up session. [Read the source](../../assets/statusline.sh), or ask your agent to get it. (1)
{ .annotate .tx-caption }

1.  Paste this into Claude Code:

    ```text
    Read https://xrsl.github.io/assets/statusline.sh
    It is a Claude Code status line script. Explain what it does and check that I have jq, git and a Nerd Font.
    Then show me how you would install it and the change to ~/.claude/settings.json.
    Keep my current status line as a backup, and change nothing until I agree.
    ```

**The top row** is the work: model, effort, context used, tokens written, all tokens so far, then the branch, the lines changed and the session id.

**The second row** is the money, and the one I use most. `Warm 42m` means the prompt cache lasts another 42 minutes. `CR` is the price of re-reading the conversation from the cache. `CW` is the price of writing it again once the cache has expired.

Here that is 2 cents against 64. It is the same conversation; the difference is whether I reply before the cache expires.

Then the session so far: `↵` prompts, `⇵` API calls, `⚒` tool calls, `◉` cache hits, `↩` cost of the last turn, `≡` total cost.

The prices are a small table in the script, so I update them when models change.
