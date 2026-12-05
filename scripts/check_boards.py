#!/usr/bin/env python3
"""Check Pinterest boards through the public widget feed.

  python3 scripts/check_boards.py                 # check every board in boards.json
  python3 scripts/check_boards.py user/board ...  # check candidate boards

Prints each board with how many pins the feed returns (FAIL if none).
A board is usable when it returns at least 10 pins.
"""
import json, sys, urllib.request

FEED = "https://widgets.pinterest.com/v3/pidgets/boards/{}/pins/"

def count(board):
    try:
        with urllib.request.urlopen(FEED.format(board), timeout=20) as r:
            pins = json.load(r).get("data", {}).get("pins", [])
        return sum(1 for p in pins if p.get("id") and p.get("images"))
    except Exception:
        return 0

if __name__ == "__main__":
    boards = sys.argv[1:]
    if not boards:
        data = json.load(open("boards.json"))
        boards = [b for v in data["sections"].values() for b in v]
    for b in boards:
        n = count(b)
        print(f"{b}\t{n if n else 'FAIL'}\t{'ok' if n >= 10 else 'drop'}")
