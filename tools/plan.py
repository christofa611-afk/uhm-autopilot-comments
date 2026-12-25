"""Pick the next day folder to render: earliest days/<date>/ with no posted.json whose posts all
fall between 1 hour and 28 days from now. Prints the date or nothing. Writes GITHUB_OUTPUT if set."""
import json, os, glob, datetime
now = datetime.datetime.now(datetime.timezone.utc)
pick = ""
for d in sorted(glob.glob("days/*/meta.json")):
    day = os.path.dirname(d)
    if os.path.exists(f"{day}/posted.json"):
        continue
    if os.path.basename(day).startswith("test-"):
        pick = os.path.basename(day); break  # test run: render and gate only
    slots = [datetime.datetime.fromisoformat(v["slot_utc"].replace("Z", "+00:00")) for v in json.load(open(d)).values()]
    if min(slots) < now + datetime.timedelta(hours=1):
        continue  # too late to schedule safely; skip
    if max(slots) <= now + datetime.timedelta(days=28):
        pick = os.path.basename(day)
        break
print(pick or "none")
if os.environ.get("GITHUB_OUTPUT"):
    open(os.environ["GITHUB_OUTPUT"], "a").write(f"day={pick}\n")
