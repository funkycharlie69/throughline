#!/bin/zsh
# Double-click to open the self-inquiry page. Answers save to ./answers/
cd "$(dirname "$0")"
exec python3 server.py
