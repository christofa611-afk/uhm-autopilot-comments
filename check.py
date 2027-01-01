"""Hourly job for the Untold History Mysteries Page.
1. Posts the planned first comment on each post that has gone live and has no Page comment yet.
2. Fails (so GitHub emails the repo owner) if a planned post is missing, did not publish on time,
   or if no posts are planned for the next 24 hours.
Needs the repository secret PAGE_TOKEN (a Page access token). The token is never printed."""
import json, os, re, sys, time, datetime, urllib.request, urllib.parse, urllib.error

PAGE = "1481784778359366"
BASE = "https://graph.facebook.com/v21.0/"
TOKEN = os.environ.get("PAGE_TOKEN", "").strip()
if not TOKEN:
    sys.exit("PAGE_TOKEN secret is missing: add it under Settings > Secrets and variables > Actions")


def call(method, path, **params):
    params["access_token"] = TOKEN
    data = None
    url = BASE + path
    if method == "GET":
        url += "?" + urllib.parse.urlencode(params)
    else:
        data = urllib.parse.urlencode(params).encode()
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            if e.code < 500 or attempt == 2:
                raise RuntimeError(f"{method} {path}: HTTP {e.code} {body[:300]}")
        except urllib.error.URLError as e:
            if attempt == 2:
                raise RuntimeError(f"{method} {path}: {e}")
        time.sleep(5 * (attempt + 1))


def ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


# Report what kind of token the secret holds (never the token itself), and warn before it expires.
token_note = ""
try:
    dbg = call("GET", "debug_token", input_token=TOKEN).get("data", {})
    exp = int(dbg.get("expires_at") or 0)
    token_note = f"token type {dbg.get('type')}, " + ("never expires" if exp == 0 else f"expires {datetime.datetime.fromtimestamp(exp, datetime.timezone.utc):%Y-%m-%d}")
    print(token_note)
except RuntimeError as e:
    dbg, exp = {}, 0
    print("token debug unavailable:", str(e)[:120])
# PAGE_TOKEN may be a Page token or the long-lived user token that manages the Page.
try:
    for acct in call("GET", "me/accounts", fields="id,access_token").get("data", []):
        if acct.get("id") == PAGE:
            TOKEN = acct["access_token"]
except RuntimeError:
    pass  # a Page token cannot list accounts; use it as is

now = datetime.datetime.now(datetime.timezone.utc)
plan = json.load(open("comments.json"))

# Affiliate links (affiliate.json): nothing posts while the list is empty. At most one a day, only
# on the evening episode, always with the disclosure, rotating links, and gated like any other text.
AFF = json.load(open("affiliate.json")) if os.path.exists("affiliate.json") else {"links": []}
AFF_LINKS = [l for l in AFF.get("links", []) if str(l.get("url", "")).startswith("https://")]
def affiliate_comment(p, page_comments):
    if not AFF_LINKS or not p["label"].endswith(" " + AFF.get("only_on", "EP")) or page_comments >= 2:
        return
    day = p["label"].split()[0]
    if sum(1 for x in done if x.startswith("affiliate")) >= AFF.get("max_per_day", 1):
        return
    n = int(datetime.date.fromisoformat(day).toordinal()) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) else 0
    link = AFF_LINKS[n % len(AFF_LINKS)]
    text = f"{link.get('text', 'Recommended').strip()} {link['url']}\n\n{AFF['disclosure']}"
    if any(re.search(b, text.lower()) for b in BAIT):
        problems.append(f"affiliate text for {p['label']} failed the bait check; not posted"); return
    r = call("POST", f"{p['post_id']}/comments", message=text)
    done.append(f"affiliate link on {p['label']}: {r.get('id')}")
problems, done = [], []
_g = {}
exec(open("pipeline/gate.py").read().split("def probe")[0].replace("D, R = sys.argv[1], sys.argv[2]", "").replace('meta = json.load(open(f"{D}/meta.json"))', ""), _g)
BAIT = _g["BAIT"] + _g["MISINFO"] + _g["HATE"]

for p in plan:
    slot = ts(p["slot_utc"])
    if slot > now or now - slot > datetime.timedelta(days=3):
        continue
    pid = p["post_id"]
    try:
        info = call("GET", pid, fields="is_published")
    except RuntimeError as e:
        problems.append(f"{p['label']} ({p['slot_utc']}): post not found: {e}")
        continue
    if not info.get("is_published"):
        if now - slot > datetime.timedelta(minutes=20):
            # Facebook missed the slot: try to publish it now, and alert either way.
            try:
                call("POST", pid, is_published="true")
                done.append(f"{p['label']} missed its slot; published it late")
                problems.append(f"{p['label']} ({p['slot_utc']}): Facebook missed the slot, the job published it late")
            except RuntimeError as e:
                problems.append(f"{p['label']} ({p['slot_utc']}): not published and could not publish: {e}")
        continue
    try:
        cm = call("GET", f"{pid}/comments", fields="from", limit="100")
        mine = [c for c in cm.get("data", []) if (c.get("from") or {}).get("id") == PAGE]
        if not mine:
            r = call("POST", f"{pid}/comments", message=p["text"])
            done.append(f"commented on {p['label']}: {r.get('id')}")
        affiliate_comment(p, len(mine))
    except RuntimeError as e:
        problems.append(f"{p['label']}: comment failed: {e}")

if exp and datetime.datetime.fromtimestamp(exp, datetime.timezone.utc) - now < datetime.timedelta(days=14):
    problems.append(f"The PAGE_TOKEN secret ({token_note}) runs out within 14 days. Save the never-expiring Page token instead.")
upcoming = [p for p in plan if now < ts(p["slot_utc"]) <= now + datetime.timedelta(hours=24)]
# The Page should get at least 3 posts every day: warn when today or the next 2 days fall short.
for dd in range(3):
    day = (now + datetime.timedelta(days=dd)).date()
    n = sum(1 for p in plan if ts(p["slot_utc"]).date() == day)
    if n < 3 and (dd > 0 or now.hour < 12):
        problems.append(f"{day}: only {n} post(s) scheduled, below the 3-a-day minimum (a script failed its checks and the reserve could not cover it, or production stalled).")
last = max((ts(p["slot_utc"]) for p in plan), default=now)
if last < now + datetime.timedelta(hours=30):
    # Normally at least ~36 h of posts are planned, so this catches a stalled production run within hours.
    problems.append(f"Only {(last - now).total_seconds() / 3600:.0f} hours of posts are planned (last one {last:%d %b %H:%M} UTC). Production has stalled or the scheduled videos are running out.")
for p in upcoming:
    try:
        info = call("GET", p["post_id"], fields="is_published")
    except RuntimeError as e:
        problems.append(f"{p['label']} ({p['slot_utc']}): scheduled post is missing: {e}")

for line in done:
    print(line)
if problems:
    print("PROBLEMS:")
    for line in problems:
        print(" -", line)
    sys.exit(1)
print(f"OK at {now:%Y-%m-%d %H:%M} UTC; {len(upcoming)} posts in the next 24h")
