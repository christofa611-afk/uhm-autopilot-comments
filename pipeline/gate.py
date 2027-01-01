#!/usr/bin/env python3
"""Pre-publish compliance gate. usage: gate.py daydir rendersdir -> prints JSON table, exit 1 on any failure"""
import sys, json, re, subprocess, os
D, R = sys.argv[1], sys.argv[2]
meta = json.load(open(f"{D}/meta.json"))
BAIT = [r"\blike if\b", r"\bcomment (yes|amen|below if)\b", r"\bshare (this )?with\b", r"\btag (someone|a friend|your)\b", r"\btype (yes|amen)\b", r"\bsmash\b", r"\bshare if\b", r"\bvote by (liking|reacting)\b", r"\bfollow for part\b"]
SLOW = ["in the year", "once upon", "hello", "welcome back", "hey guys"]
HATE = [r"\bsavages?\b", r"\bprimitive tribes?\b", r"\bbarbaric natives\b", r"\bsubhuman", r"\binferior race", r"\bdark continent\b", r"\buncivili[sz]ed\b"]
MISINFO = [r"100% proof", r"scientists admit", r"they don'?t want you to know", r"\bbanned history\b", r"truth they hid", r"\bproven fact\b"]
BAIT += [r"don'?t scroll", r"only 1% ", r"\bwatch till the end\b"]
GRAPHIC = [r"\bexecut", r"\bself-harm", r"\bbloody\b", r"\bblood", r"\bgore", r"\btortur", r"\bflog", r"\bwhip", r"\bshackl", r"\bchain(s|ed)\b", r"\bcorpse", r"\bdead bod", r"\bbehead", r"\bmutilat", r"\bnaked\b", r"\bnude", r"\bsuicide", r"\bslave auction"]
# phrases added by tools/policywatch.py when Meta's policy pages change (it only ever adds)
for _pf in ("pipeline/policy_extra.json", os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "policy_extra.json")):
    if os.path.exists(_pf):
        BAIT += [r"\b" + re.escape(x.lower()) + r"\b" for x in json.load(open(_pf)).get("phrases", [])]
        break
def probe(p):
    j = json.loads(subprocess.run(f"ffprobe -v error -show_entries format=duration:stream=width,height,codec_type,r_frame_rate -of json '{p}'", shell=True, capture_output=True, text=True).stdout)
    v = [s for s in j["streams"] if s["codec_type"] == "video"][0]
    return float(j["format"]["duration"]), v["width"], v["height"], v["r_frame_rate"]
def lufs(p):
    e = subprocess.run(f"ffmpeg -nostats -i '{p}' -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
rows, ok_all = [], True
for k, m in meta.items():
    s = json.load(open(f"{D}/{k}.json")); p = f"{R}/{k}.mp4"; fails = []
    if not os.path.exists(p): rows.append({"id": s["id"], "gate": "FAIL", "fails": ["missing render"]}); ok_all = False; continue
    d, w, h, fps = probe(p); L = lufs(p)
    log = open(f"{R}/{k}.log").read(); info = json.loads(log.strip().splitlines()[-1])
    if s["kind"] == "reel":
        if not (30 <= d <= 60): fails.append(f"runtime {d:.0f}s outside 30-60")
        if (w, h) != (1080, 1920): fails.append("not 9:16")
    else:
        if not (180 <= d <= 480): fails.append(f"runtime {d:.0f}s outside 180-480")
        if os.environ.get("UHM_EP_MIN") and d < float(os.environ["UHM_EP_MIN"]): fails.append(f"runtime {d:.0f}s below chosen {os.environ['UHM_EP_MIN']}s")
        if (w, h) != (1920, 1080): fails.append("not 16:9")
        if len(m["title"]) < 60 or len(m["title"]) > 90: fails.append(f"title length {len(m['title'])}")
    if d / info["shots"] > 5.2: fails.append(f"avg shot {d/info['shots']:.1f}s > 5s")
    if not (-15.5 <= L <= -12.5): fails.append(f"loudness {L} LUFS")
    first = s["segments"][0]["text"].lower()
    if any(first.startswith(x) for x in SLOW): fails.append("slow opening")
    if not s["segments"][-1]["text"].strip().endswith("?"): fails.append("no open-loop question ending")
    alltext = " ".join([x["text"] for x in s["segments"]] + [" ".join(x["shots"]) for x in s["segments"]] + [m["title"], m["caption"], m["pinned_comment"], s.get("hook_text", "")]).lower()
    for pat in BAIT:
        if re.search(pat, alltext): fails.append("engagement bait: " + pat)
    for pat in GRAPHIC:
        if re.search(pat, alltext): fails.append("graphic/sensitive term: " + pat)
    for pat in HATE:
        if re.search(pat, alltext): fails.append("hate/dehumanizing term: " + pat)
    for pat in MISINFO:
        if re.search(pat, alltext): fails.append("misleading claim phrasing: " + pat)
    script_txt = " ".join(x["text"] for x in s["segments"]).lower()
    if re.search(r"americas|atlantis|aliens|lost continent", script_txt) and not re.search(r"unproven|debated|theory|no (archaeological )?evidence", script_txt):
        fails.append("speculative claim without DEBATED/UNPROVEN label")
    if s["kind"] == "episode" and not re.search(r"documented|record|source|wrote", script_txt): fails.append("no documented source named")
    ent = re.findall(r"\b[A-Z][a-z]+", m["title"])
    if s["kind"] == "episode" and len(ent) < 2: fails.append("title lacks searchable entity")
    if re.search(r"\.(mp3|wav|m4a|aac)\b", log): fails.append("external audio file referenced")
    if "ai-generated" not in m["caption"].lower(): fails.append("AI disclosure missing from caption")
    if not (3 <= len(m["hashtags"]) <= 5): fails.append("hashtag count")
    if not os.path.exists(f"/opt/uhm/work/{k}/caps.ass"): fails.append("captions missing")
    ok = not fails; ok_all &= ok
    rows.append({"key": k, "id": s["id"], "slot_sast": m["slot_sast"], "format": f"{s['kind']} {w}x{h} {d:.0f}s", "shots": info["shots"], "avg_shot_s": round(d/info["shots"], 1), "lufs": L, "ai_disclosure": "caption + on-screen", "gate": "PASS" if ok else "FAIL", "fails": fails})
print(json.dumps(rows, indent=1)); sys.exit(0 if ok_all else 1)
