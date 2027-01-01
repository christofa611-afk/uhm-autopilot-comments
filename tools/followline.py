"""Add the follow prompt to a day's scripts, captions and first comments (from 5 Jan 2027 on).
usage: followline.py [DATE ...]   no dates = every unposted day from 2027-01-05. Prints changed days.

Reels: "Full story in Season X, Episode Y." in the last segment is replaced by the spoken follow
line, and that sentence moves into the caption. Episodes: the follow line becomes its own segment
just before the closing question. Every caption ends with the caption follow line, and the first
comment becomes "One more detail: <fact>. Follow the Page for the next chapter."
Idempotent: a day whose episode already has the follow line is left alone (meta.json must keep
only the four slot keys, which plan.py, gate.py and publish.py iterate)."""
import json, os, re, sys, glob

START = "2027-01-05"
REEL_LINE = "Follow Untold History Mysteries for the true stories history books left out."
EP_LINE = "If real history grips you more than fiction, follow Untold History Mysteries."
CAP_LINE = "Follow Untold History Mysteries for a true story every day."
TEASE = re.compile(r"^(Full story in [^.?!]+\.|Season \w+ is coming\.)\s*")
TAIL = re.compile(r"\s*(Full story:|Next:|Next episode|Episode \d+:|Season \d+:|Coming up).*$", re.S)


def first_comment(p):
    fact = TAIL.sub("", p).strip()
    if not fact or fact.startswith("One more detail:"):
        return p
    if not fact.endswith((".", "!", "?")):
        fact += "."
    return f"One more detail: {fact} Follow the Page for the next chapter."


def apply(day):
    D = f"days/{day}"
    mp = f"{D}/meta.json"
    meta = json.load(open(mp))
    if os.path.exists(f"{D}/posted.json") or EP_LINE in open(f"{D}/EP.json").read():
        return False
    for k in ("R1", "R2", "R3", "EP"):
        sp = f"{D}/{k}.json"
        s = json.load(open(sp))
        m = meta[k]
        last = s["segments"][-1]
        moved = ""
        if s["kind"] == "reel":
            mt = TEASE.match(last["text"])
            if mt:
                moved = mt.group(1) if mt.group(1).startswith("Full story") else ""
                rest = last["text"][mt.end():]
                keep = mt.group(1) + " " if not moved else ""
                last["text"] = f"{keep}{REEL_LINE} {rest}".strip()
            else:
                last["text"] = f"{REEL_LINE} {last['text']}"
            last["highlight"] = list(dict.fromkeys(["follow"] + last.get("highlight", [])))
        else:
            seg = {"text": EP_LINE, "amb": last.get("amb", "none"), "highlight": ["follow"],
                   "shots": list(last.get("shots", []))[:2] or ["ancient manuscripts on a wooden table by lamplight"]}
            s["segments"].insert(len(s["segments"]) - 1, seg)
        json.dump(s, open(sp, "w"), indent=1, ensure_ascii=False)
        cap = m["caption"].rstrip()
        if moved:
            parts = cap.split("\n\n")
            parts[0] = parts[0] + "\n" + moved
            cap = "\n\n".join(parts)
        m["caption"] = cap + "\n\n" + CAP_LINE
        m["pinned_comment"] = first_comment(m["pinned_comment"])
    json.dump(meta, open(mp, "w"), indent=1, ensure_ascii=False)
    return True


if __name__ == "__main__":
    days = sys.argv[1:] or sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob("days/*/meta.json"))
    for d in days:
        if d >= START and not d.startswith("test-") and os.path.exists(f"days/{d}/meta.json") and apply(d):
            print(d)
