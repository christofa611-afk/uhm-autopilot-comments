"""Gate a rendered day, then schedule each video on the Page and record it.
usage: publish.py <day>   expects out/<K>.mp4, out/<K>.log and /opt/uhm/work/<K>/caps.ass"""
import json, os, sys, subprocess, datetime, urllib.request, urllib.parse
DAY = sys.argv[1]; D = f"days/{DAY}"; O = "out"
PAGE = "1481784778359366"; B = "https://graph.facebook.com/v21.0/"
TOKEN = os.environ["PAGE_TOKEN"].strip()

def call(method, path, **q):
    q["access_token"] = TOKEN
    url = B + path
    data = None
    if method == "GET": url += "?" + urllib.parse.urlencode(q)
    else: data = urllib.parse.urlencode(q).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method), timeout=120) as r:
        return json.load(r)

try:
    for a in call("GET", "me/accounts", fields="id,access_token").get("data", []):
        if a["id"] == PAGE: TOKEN = a["access_token"]
except Exception:
    pass

g = subprocess.run(["python3", "pipeline/gate.py", D, O], capture_output=True, text=True, env=dict(os.environ, UHM_EP_MIN="300"))
print(g.stdout[-3000:], g.stderr[-2000:])
if g.returncode != 0 or "FAIL" in g.stdout:
    sys.exit("Policy gate failed: nothing scheduled for " + DAY)

meta = json.load(open(f"{D}/meta.json"))
if DAY.startswith("test-"):
    json.dump({"test": "gate passed, nothing scheduled"}, open(f"{D}/posted.json", "w"))
    print("TEST RUN: gate passed; nothing scheduled"); sys.exit(0)
posted = {}
for k, m in meta.items():
    when = int(datetime.datetime.fromisoformat(m["slot_utc"].replace("Z", "+00:00")).timestamp())
    desc = m["caption"] + "\n\n" + " ".join(m["hashtags"])
    for attempt in range(3):
        r = subprocess.run(["curl", "-s", "-X", "POST", f"{B}{PAGE}/videos", "-F", f"source=@{O}/{k}.mp4",
                            "--form-string", "title=" + m["title"], "--form-string", "description=" + desc,
                            "--form-string", "published=false", "--form-string", f"scheduled_publish_time={when}",
                            "--form-string", "access_token=" + TOKEN], capture_output=True, text=True)
        try:
            vid = json.loads(r.stdout)["id"]; break
        except Exception:
            print("upload retry", k, r.stdout[:300])
    else:
        sys.exit(f"upload failed for {k}")
    info = {}
    for _ in range(10):
        info = call("GET", vid, fields="post_id,status")
        if info.get("post_id"): break
        subprocess.run(["sleep", "15"])
    try: call("POST", vid, is_ai_generated="true")
    except Exception as e: print("ai label failed", k, e)
    pid = f"{PAGE}_{info['post_id']}" if info.get("post_id") else vid
    posted[k] = {"slot_utc": m["slot_utc"], "video_id": vid, "post_id": pid}
    print("scheduled", k, m["slot_utc"], pid)

json.dump(posted, open(f"{D}/posted.json", "w"), indent=1)
plan = json.load(open("comments.json"))
have = {p["post_id"] for p in plan}
for k, v in posted.items():
    if v["post_id"] not in have:
        plan.append({"label": f"{DAY} {k}", "slot_utc": v["slot_utc"], "post_id": v["post_id"], "text": meta[k]["pinned_comment"]})
plan.sort(key=lambda x: x["slot_utc"])
json.dump(plan, open("comments.json", "w"), indent=1, ensure_ascii=False)
