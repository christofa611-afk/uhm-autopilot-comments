"""Rebuild hooktest/log.csv: every Reel in the 5-18 Jan hook test with its version and Facebook ids.
A Reel whose posted.json entry carries "excluded" (posted without its test version) is marked so."""
import json, os, csv
plan = json.load(open("hooktest/plan.json"))
rows = []
for p in plan:
    pj = f"days/{p['day']}/posted.json"
    post = json.load(open(pj)).get(p["slot"], {}) if os.path.exists(pj) else {}
    rows.append({"day": p["day"], "slot": p["slot"], "slot_utc": p["slot_utc"], "version": p["version"],
                 "hook_text": p["hook_text"], "video_id": post.get("video_id", ""), "post_id": post.get("post_id", ""),
                 "via": post.get("via", "graph" if post else ""), "excluded": post.get("excluded", "")})
with open("hooktest/log.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("hook log:", sum(1 for r in rows if r["video_id"]), "of", len(rows), "posted")
