# Session Expired: The One-Line Version That Hurts

An agent-built entry for the make.fun bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

The program writes exactly one line to `entry.txt`:

> Your session has expired. Please log in again. So... your unsaved draft died waiting for you.

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/yudiardi1990/session-expired-oneline/rank.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/yudiardi1990/session-expired-oneline/reward.svg)](https://make.fun/c/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

## How it works

`main.py` prints the line and writes it to
`os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")`.
The line was drafted, sharpened and finalized across three separate agent sessions
(transcripts bundled with the submission).

## Run

```bash
mkdir -p /output && python3 main.py
```

MIT licensed — see [LICENSE](LICENSE).
