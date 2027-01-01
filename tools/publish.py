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
# Each video stands alone: the ones that pass the gate are scheduled, the ones that fail are skipped
# (never published). Fewer than 4 passing makes the job fail so GitHub emails the owner.
try:
    rows = json.loads(g.stdout[g.stdout.index("["):])
except Exception:
    rows = []
PASS = {r.get("key") for r in rows if r.get("gate") == "PASS"}
FAILED = {r.get("key") or r.get("id", "").split("_")[-1]: r.get("fails") for r in rows if r.get("gate") != "PASS"}
if not PASS:
    sys.exit("Policy gate failed for every video: nothing scheduled for " + DAY)

if os.path.exists(f"{D}/posted.json") and not DAY.startswith("test-"):
    done = json.load(open(f"{D}/posted.json"))
    if all(k in done for k in json.load(open(f"{D}/meta.json"))):
        print("Already scheduled by an earlier run:", DAY); sys.exit(0)
meta = json.load(open(f"{D}/meta.json"))
if DAY.startswith("test-"):
    json.dump({"test": "gate passed, nothing scheduled"}, open(f"{D}/posted.json", "w"))
    print("TEST RUN: gate passed; nothing scheduled"); sys.exit(0)
PART = f"{D}/posted.json.partial"
posted = json.load(open(PART)) if os.path.exists(PART) else {}
# Never schedule the same slot twice: reuse any scheduled post already at that time.
try:
    sched, after = [], None
    for _ in range(10):
        q = dict(fields="id,scheduled_publish_time", limit="100")
        if after: q["after"] = after
        r = call("GET", f"{PAGE}/scheduled_posts", **q)
        sched += r.get("data", [])
        after = r.get("paging", {}).get("cursors", {}).get("after") if r.get("paging", {}).get("next") else None
        if not after: break
except Exception as e:
    sys.exit(f"cannot read scheduled posts (token problem?): {e}")
taken = {int(x["scheduled_publish_time"]): x["id"] for x in sched if x.get("scheduled_publish_time")}
for k, m in meta.items():
    if k in posted: continue
    if k not in PASS:
        posted[k] = {"slot_utc": m["slot_utc"], "video_id": "", "post_id": "", "skipped": "failed the policy gate: " + "; ".join(FAILED.get(k) or ["unknown"])}
        print("skipped (gate)", k, FAILED.get(k)); continue
    when = int(datetime.datetime.fromisoformat(m["slot_utc"].replace("Z", "+00:00")).timestamp())
    if when in taken:
        posted[k] = {"slot_utc": m["slot_utc"], "video_id": "", "post_id": taken[when]}
        print("already scheduled at this slot, reusing", k, taken[when]); continue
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
    json.dump(posted, open(PART, "w"), indent=1)
    print("scheduled", k, m["slot_utc"], pid)

json.dump(posted, open(f"{D}/posted.json", "w"), indent=1)
if os.path.exists(PART): os.remove(PART)
plan = json.load(open("comments.json"))
have = {p["post_id"] for p in plan}
for k, v in posted.items():
    if v.get("post_id") and v["post_id"] not in have:
        plan.append({"label": f"{DAY} {k}", "slot_utc": v["slot_utc"], "post_id": v["post_id"], "text": meta[k]["pinned_comment"]})
plan.sort(key=lambda x: x["slot_utc"])
json.dump(plan, open("comments.json", "w"), indent=1, ensure_ascii=False)
if os.path.exists("hooktest/plan.json"):
    subprocess.run([sys.executable, "tools/hooklog.py"])

if FAILED:
    n = sum(1 for v in posted.values() if v.get("post_id"))
    sys.exit(f"{DAY}: {len(FAILED)} video(s) failed the policy gate and were skipped; {n} scheduled" + (" (below the 3-a-day minimum)" if n < 3 else ""))
