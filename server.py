#!/usr/bin/env python3
"""Local-only server for the self-inquiry page. Saves answers next to this file, in ./answers/."""
import datetime
import json
import os
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "answers"
JSON_PATH = DATA / "answers.json"
MD_PATH = DATA / "answers.md"
HISTORY_PATH = DATA / "history.jsonl"
PORT = 4747
LOCK = threading.Lock()


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def load():
    if JSON_PATH.exists():
        return json.loads(JSON_PATH.read_text(encoding="utf-8"))
    return {}


def atomic_write(path, text):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def render_md(answers):
    items = sorted(answers.values(), key=lambda a: a.get("order", 0))
    out = ["# Self-inquiry", "", f"_Last updated {now()}_", ""]
    chapter = None
    for a in items:
        if not a.get("text", "").strip():
            continue
        if a.get("chapter") != chapter:
            chapter = a.get("chapter")
            out += [f"## {chapter}", ""]
        out += [f"### {a.get('question', '')}", "", f"_{a.get('updated', '')}_", "", a["text"].strip(), ""]
    return "\n".join(out)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send(200, (ROOT / "index.html").read_bytes(), "text/html")
        elif self.path == "/api/answers":
            with LOCK:
                self.send(200, json.dumps({"answers": load(), "folder": str(DATA).replace(str(Path.home()), "~")}))
        else:
            self.send(404, "{}")

    def do_POST(self):
        if self.path != "/api/answer":
            return self.send(404, "{}")
        length = int(self.headers.get("Content-Length", 0))
        if length > 2_000_000:
            return self.send(413, "{}")
        p = json.loads(self.rfile.read(length) or b"{}")
        qid = str(p.get("id", ""))
        if not qid:
            return self.send(400, "{}")
        with LOCK:
            answers = load()
            prev = answers.get(qid, {}).get("text", "")
            text = str(p.get("text", ""))
            entry = {
                "order": p.get("order", 0),
                "chapter": p.get("chapter", ""),
                "question": p.get("question", ""),
                "text": text,
                "updated": now(),
            }
            answers[qid] = entry
            atomic_write(JSON_PATH, json.dumps(answers, ensure_ascii=False, indent=2))
            atomic_write(MD_PATH, render_md(answers))
            if text != prev:
                with HISTORY_PATH.open("a", encoding="utf-8") as h:
                    h.write(json.dumps({"id": qid, "at": entry["updated"], "text": text}, ensure_ascii=False) + "\n")
        self.send(200, json.dumps({"ok": True, "updated": entry["updated"]}))


def main():
    DATA.mkdir(exist_ok=True)
    url = f"http://127.0.0.1:{PORT}/"
    try:
        server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        webbrowser.open(url)  # already running
        return
    threading.Timer(0.4, lambda: webbrowser.open(url)).start()
    print(f"Self-inquiry running at {url}\nAnswers: {DATA}\nClose this window (or Ctrl+C) to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
