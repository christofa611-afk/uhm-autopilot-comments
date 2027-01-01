"""Fallback when generate.py writes nothing: move the oldest script from reserve/ (written and
checked by Claude, not tied to a date) into the earliest open date, once it is 10 days away or less.
usage: reserve.py   prints the date it filled, or nothing. If the reserve is empty the slot stays
empty and the hourly check emails the user; nothing unchecked is ever posted."""
import json, os, glob, shutil, datetime, sys
sys.path.insert(0, "writer")
from common import slots
now = datetime.datetime.now(datetime.timezone.utc)
days = {os.path.basename(os.path.dirname(p)) for p in glob.glob("days/*/meta.json")}
target = now.date() + datetime.timedelta(days=1)
while target.isoformat() in days:
    target += datetime.timedelta(days=1)
# only when the date is close: until then the AI writer keeps retrying every 2 hours (busy or
# rate-limited free models recover), so the reserve is kept for real failures
if datetime.datetime.combine(target, datetime.time(12, 30), datetime.timezone.utc) > now + datetime.timedelta(days=10):
    sys.exit(0)
pool = sorted(d for d in glob.glob("reserve/*/") if os.path.exists(d + "meta.json"))
if not pool:
    print("reserve is empty", file=sys.stderr); sys.exit(0)
T = target.isoformat(); dst = f"days/{T}"
shutil.move(pool[0].rstrip("/"), dst)
meta = json.load(open(f"{dst}/meta.json"))
for k, (sast, utc) in slots(T).items():
    meta[k]["slot_sast"], meta[k]["slot_utc"] = sast, utc
json.dump(meta, open(f"{dst}/meta.json", "w"), indent=1, ensure_ascii=False)
json.dump({"from": pool[0]}, open(f"{dst}/reserve.json", "w"))
print(T)
