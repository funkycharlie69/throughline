# Throughline

43 questions about who you are underneath whatever project you happen to be working on. One question per screen, and once you have written something, a harder second question appears below it.

Everything stays on your machine. Answers save as you type to `answers/` inside this folder, and that folder is git-ignored.

## Run it

Needs Python 3 (already on macOS). No dependencies.

```sh
git clone https://github.com/funkycharlie69/throughline.git
cd throughline
python3 server.py
```

It opens `http://127.0.0.1:4747` in your browser. Keep the terminal open while you write. On a Mac you can double-click `start.command` instead.

## Or ask your agent

Paste this into Claude Code, Codex or similar:

> Clone https://github.com/funkycharlie69/throughline and run `python3 server.py` in it. Do not read the answers folder.

## Where your answers go

| File | Contents |
|---|---|
| `answers/answers.md` | Readable version, by chapter |
| `answers/answers.json` | Current state of every answer |
| `answers/history.jsonl` | Every revision, timestamped, so you can see how your answers change over time |

## Keys

`⌘↵` next, `⌘⇧↵` back, `esc` list of all questions. Write in any language. Skip around.

## Advice

Leave the last chapter (Pattern) for another day, after reading everything back. If you later ask an AI to read your answers, do the Pattern chapter yourself first, or you will adopt its reading of you instead of finding your own.
