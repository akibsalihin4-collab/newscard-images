#!/usr/bin/env python3
"""Stop repeat news. Usage: python3 tools/check_repeat.py KEYWORD [KEYWORD ...]
Lists every live Instagram post and posted.json entry containing ANY keyword.
Exit 0 = no match, 1 = possible repeat (read the matches), 2 = feed unreadable (do not post)."""
import json, os, subprocess, sys
keys = [k.lower() for k in sys.argv[1:] if k.strip()]
if not keys:
    sys.exit(__doc__)
url = ("https://graph.facebook.com/v21.0/17841425414075098/media"
       "?fields=timestamp,caption,permalink&limit=50")
try:
    out = subprocess.run(["curl", "-sg", "-m", "60", url], capture_output=True, text=True).stdout
    live = json.loads(out)["data"]
    assert live
except Exception as e:
    print("FEED UNREADABLE - do not post:", repr(e)); sys.exit(2)
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log = json.load(open(os.path.join(root, "posted.json"), encoding="utf-8"))
items = [("LIVE", m["timestamp"], m.get("caption") or "", m["permalink"]) for m in live]
items += [("LOG " + x.get("status", ""), f"{x.get('date')} {x.get('time')}", x.get("headline") or x.get("title") or "", x.get("permalink") or "") for x in log]
hits = [i for i in items if any(k in i[2].lower() for k in keys)]
for kind, when, text, link in hits:
    print(f"[{kind}] {when} {link}\n    {text[:220]!r}")
blank = sum(not (m.get("caption") or "").strip() for m in live)
print(f"{len(live)} live posts checked, {len(hits)} match(es), {blank} live post(s) have no caption")
sys.exit(1 if hits else 0)
