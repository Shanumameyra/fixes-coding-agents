# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Shanumameyra/fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/Shanumameyra/fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
"One Sentence That Fixes Coding Agents" ($2).

## The line

> Reproduce the bug with a failing test before you touch the code, and do not call it fixed until that test passes.

The line targets the failure mode every coding agent slips into:
declaring a fix done without proof. It closes the loop the agent
would otherwise skip — reproduce first with a failing test, and let
that same test be the judge of whether the fix counts. It is written
to paste unchanged into a system prompt or `CLAUDE.md`.

## How it works

`main.py` (Python 3.13, standard library only, fully deterministic)
writes exactly that one sentence to `/output/entry.txt`. The line is
113 characters, inside the 1–200 character gate, and one sentence.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
