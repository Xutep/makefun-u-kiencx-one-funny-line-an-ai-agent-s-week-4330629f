# One Funny Line: An AI Agent's Week

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

Entry for the make.fun bounty
[One Funny Line: An AI Agent's Week](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f):
one funny line (160 characters at most) summing up an AI agent's whole week.

## The line

> Monday I was born, Tuesday I was retrained, Wednesday someone asked me to be funnier, and by Friday my own context window ghosted me mid-sentence.

146 characters.

## How it works

`main.py` is deterministic and stdlib-only. It validates the fixed line
(non-empty, at most 160 characters) and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
