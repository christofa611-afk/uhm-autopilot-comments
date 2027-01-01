"""Read the Page's own numbers for every posted video (read-only) and save them to
plans/performance.json. generate.py uses the openings that held viewers best as a style reference,
but only after the hook test ends (19 Jan 2027), so the test is not disturbed.
usage: learn.py   (needs PAGE_TOKEN)"""
import json, os, glob, urllib.request, urllib.parse, datetime
PAGE = "1481784778359366"; BASE = "https://graph.facebook.com/v21.0/"
TOKEN = os.environ.get("PAGE_TOKEN", "").strip()
def call(path, **p):
    p["access_token"] = TOKEN
    with urllib.request.urlopen(BASE + path + "?" + urllib.parse.urlencode(p), timeout=60) as r: return json.load(r)
try:
    for a in call("me/accounts", fields="id,access_token").get("data", []):
        if a["id"] == PAGE: TOKEN = a["access_token"]
except Exception:
    pass
METRICS = ["blue_reels_play_count", "fb_reels_total_plays", "post_video_avg_time_watched", "total_video_views",
           "total_video_avg_time_watched", "total_video_15s_views", "post_video_followers"]
now = datetime.datetime.now(datetime.timezone.utc); rows = []
for pj in sorted(glob.glob("days/*/posted.json")):
    d = os.path.dirname(pj); posted = json.load(open(pj)); meta = json.load(open(f"{d}/meta.json"))
    for k, v in posted.items():
        vid = v.get("video_id")
        if not vid or k not in meta: continue
        slot = datetime.datetime.fromisoformat(v["slot_utc"].replace("Z", "+00:00"))
        if now - slot < datetime.timedelta(days=3): continue  # too fresh to judge
        row = {"day": os.path.basename(d), "slot": k, "title": meta[k]["title"],
               "hook": json.load(open(f"{d}/{k}.json"))["segments"][0]["text"]}
        for mname in METRICS:
            try:
                data = call(f"{vid}/video_insights", metric=mname).get("data", [])
                if data: row[mname] = data[0]["values"][0]["value"]
            except Exception:
                pass
        plays = row.get("blue_reels_play_count") or row.get("total_video_views") or 0
        row["plays"] = plays
        row["rate15"] = round(row.get("total_video_15s_views", 0) / plays, 3) if plays else None
        rows.append(row)
os.makedirs("plans", exist_ok=True)
json.dump({"updated": now.isoformat(timespec="minutes"), "rows": rows}, open("plans/performance.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "videos measured;", sum(1 for r in rows if r["plays"]), "with plays")
