"""Never run out of content: when the written days end, add the next calendar day as an encore
of an earlier original day, cycling through the library in series order.
usage: rerun.py   creates at most one days/<date>/ folder and prints its date (or nothing)."""
import json, os, glob, shutil, datetime
now = datetime.datetime.now(datetime.timezone.utc)
HORIZON = now + datetime.timedelta(days=27)
SLOTS = {"R1": ("12:30", "14:30", 0), "R2": ("16:30", "18:30", 0), "EP": ("19:00", "21:00", 0), "R3": ("23:30", "01:30", 1)}

import sys
REPLACE = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--replace" else None
days = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob("days/*/meta.json") if not os.path.basename(os.path.dirname(p)).startswith("test-"))
if not days:
    raise SystemExit
if REPLACE:
    # a generated day failed the render gate: swap it for an encore so the slot is not lost
    target = datetime.date.fromisoformat(REPLACE)
    shutil.rmtree(f"days/{REPLACE}", ignore_errors=True)
    days = [d for d in days if d != REPLACE]
else:
    last = datetime.date.fromisoformat(days[-1])
    target = max(last + datetime.timedelta(days=1), now.date() + datetime.timedelta(days=1))
    if datetime.datetime.combine(target, datetime.time(23, 30), datetime.timezone.utc) > HORIZON:
        raise SystemExit  # not needed yet
originals = [d for d in days if not os.path.exists(f"days/{d}/rerun.json") and os.path.exists(f"days/{d}/posted.json")]
reruns = len(days) - len(originals)
src = originals[reruns % len(originals)]
T = target.isoformat(); dst = f"days/{T}"
os.makedirs(dst, exist_ok=True)
for k in ("EP", "R1", "R2", "R3"):
    shutil.copy(f"days/{src}/{k}.json", f"{dst}/{k}.json")
meta = json.load(open(f"days/{src}/meta.json"))
for k, m in meta.items():
    utc, sast, plus = SLOTS[k]
    m["slot_utc"] = f"{T}T{utc}:00Z"
    m["slot_sast"] = f"{(target + datetime.timedelta(days=plus)).isoformat()} {sast}"
    if not m["caption"].startswith("Encore"):
        m["caption"] = "Encore from the archive.\n\n" + m["caption"]
json.dump(meta, open(f"{dst}/meta.json", "w"), indent=1, ensure_ascii=False)
json.dump({"source": src, "cycle": reruns // len(originals) + 1}, open(f"{dst}/rerun.json", "w"))
print(T)
