# Agent instructions

- To start: `python3 server.py` (stdlib only, binds to 127.0.0.1:4747, opens the browser).
- `answers/` holds the user's private answers. Never read, summarize, commit, upload or delete it unless the user explicitly asks in this session.
- Never commit `answers/`. It is git-ignored; keep it that way.
- If the user asks for help interpreting answers, suggest they finish the "IX · Pattern" chapter themselves first.
