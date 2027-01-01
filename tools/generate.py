"""Write the next new day with GitHub Models, grounded in Wikipedia, then fact-check it.
usage: generate.py [--test]   prints the date it wrote, or nothing (the encore fallback then runs).
Needs GITHUB_TOKEN with models:read. Never publishes anything itself."""
import json, os, re, sys, glob, datetime, urllib.request, urllib.parse
sys.path.insert(0, "writer")
from common import write, m as mkmeta
TEST = "--test" in sys.argv
MODELS = ["openai/gpt-4.1", "openai/gpt-4o"]
TOKEN = os.environ.get("GITHUB_TOKEN", "")
now = datetime.datetime.now(datetime.timezone.utc)

def log(*a): print(*a, file=sys.stderr)

# ---- which date and topic ----
days = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob("days/*/meta.json") if not os.path.basename(os.path.dirname(p)).startswith("test-"))
last = datetime.date.fromisoformat(days[-1])
target = max(last + datetime.timedelta(days=1), now.date() + datetime.timedelta(days=1))
if not TEST and datetime.datetime.combine(target, datetime.time(23, 30), datetime.timezone.utc) > now + datetime.timedelta(days=27):
    sys.exit(0)
used = set()
for p in glob.glob("days/*/EP.json"):
    used.add(json.load(open(p)).get("id", "").split("_")[0])
topics = json.load(open("plans/topics.json"))
todo = [t for t in topics if t["tag"] not in used]
if not todo:
    log("topic list finished"); sys.exit(0)
topic = todo[0]
prev_title = None
for p in sorted(glob.glob("days/*/meta.json"), reverse=True):
    if not os.path.exists(os.path.dirname(p) + "/rerun.json"):
        prev_title = json.load(open(p))["EP"]["title"].split("|")[0].strip(); break
nxt = todo[1]["title"] if len(todo) > 1 else None

# ---- sources ----
def wiki(title):
    q = urllib.parse.urlencode({"action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1, "titles": title, "format": "json"})
    req = urllib.request.Request("https://en.wikipedia.org/w/api.php?" + q, headers={"User-Agent": "uhm-history-bot/1.0 (GitHub Actions)"})
    pages = json.load(urllib.request.urlopen(req, timeout=60))["query"]["pages"]
    for pg in pages.values():
        if pg.get("extract"): return pg["title"], pg["extract"]
    return None, ""
sources, text = [], ""
for w in topic["wiki"]:
    try:
        t, ex = wiki(w)
    except Exception as e:
        log("wiki failed", w, e); continue
    if ex:
        ex = re.split(r"\n== (See also|References|Notes|Further reading|External links) ==", ex)[0]
        sources.append(f"https://en.wikipedia.org/wiki/{urllib.parse.quote(t.replace(' ', '_'))}")
        text += f"\n\n### SOURCE: {t}\n{ex[:14000]}"
if len(text) < 2000:
    log("not enough source text"); sys.exit(0)

def ask(messages, want_json=True):
    for model in MODELS:
        body = {"model": model, "messages": messages, "temperature": 0.4}
        if want_json: body["response_format"] = {"type": "json_object"}
        req = urllib.request.Request("https://models.github.ai/inference/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
                                              "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
                                              "User-Agent": "uhm-history-bot/1.0"})
        raw = ""
        try:
            resp = urllib.request.urlopen(req, timeout=300)
            raw = resp.read().decode()
            if not raw.lstrip().startswith("{"):
                log("model odd reply", model, resp.status, resp.headers.get("Content-Type"), len(json.dumps(body)))
            c = json.loads(raw)["choices"][0]["message"]["content"]
            if want_json:
                c = c.strip()
                if c.startswith("```"): c = c.split("\n", 1)[1].rsplit("```", 1)[0]
                return json.loads(c)
            return c
        except urllib.error.HTTPError as e:
            log("model failed", model, e.code, e.read().decode()[:400])
        except Exception as e:
            log("model failed", model, str(e)[:200], raw[:400])
    return None

RULES = f"""You write scripts for a Facebook history documentary page, "Untold History Mysteries". Audience: general English-speaking viewers.
Episode {topic['tag']} ("{topic['season']}"): {topic['title']}. Angle: {topic['angle']}.
Previous episode: {prev_title or 'none'}. Next episode teaser: {nxt or 'the next story'}.

HARD RULES
- Use ONLY facts stated in the SOURCES below. Do not add any fact, number, name or date that is not in the SOURCES. If the sources disagree or say something is uncertain, say "debated" or "tradition says".
- No graphic violence, injuries, blood, torture, chains, nudity or cruelty, in words or in visual prompts. Describe conflict through decisions, politics and outcomes.
- No engagement bait (never "like", "share", "comment", "follow", "tag"). No hate. No sensational false claims.
- First sentence is a 3-second hook, never starting with "In the year".
- Every video ends with an open question as its final sentence, ending with "?".

OUTPUT: one JSON object:
{{
 "EP": [segments],  "R1": [segments], "R2": [segments], "R3": [segments],
 "meta": {{"EP": {{"title":..., "caption":..., "hashtags":[...], "pinned_comment":...}}, "R1": {{...}}, "R2": {{...}}, "R3": {{...}}}}
}}
Each segment: {{"text": narration of 24-32 words, "shots": [two short visual prompts for an AI video model: place, objects, era, light, camera; no text, no gore], "amb": "wind" or "fire", "highlight": [2-3 words or short phrases copied exactly from text], "overlay": optional}}.
- EP: 32 to 34 segments, 880 to 950 words in total, in 4 acts. Put "overlay": "ACT ONE • <3-4 WORD NAME>" on the first segment of each act (ACT ONE..ACT FOUR) and "NEXT • <NAME>" on the teaser segment. Segment 2 or 3 names the sources in plain words. End with the teaser then the final question.
- R1, R2, R3: each 9 to 10 segments, 90 to 110 words total, each a different angle from the episode, last segment says "Full story in {topic['tag'][:3].replace('S0','Season ')}, Episode {int(topic['tag'][4:])}." then the question.
- Titles: 65 to 88 characters, start with a searchable name/place, end with " | {topic['tag'][:3]} EP{topic['tag'][4:]}".
- Captions: 2-4 short lines summarising, then "Documented: ..." naming the sources' evidence and, if any, "Debated: ...", then a blank line and the question. Do NOT add any AI disclosure; it is added automatically.
- hashtags: 4-5 from #UntoldHistory #AfricanHistory #HistoricalMystery #HistoryDocumentary #AncientAfrica plus 1-2 topic tags.
- pinned_comment: one extra sourced fact and the next episode name. No questions to the audience.
"""

draft = ask([{"role": "system", "content": RULES}, {"role": "user", "content": "SOURCES:" + text}])
if not draft: sys.exit(0)

# ---- automatic checks ----
g = {}
exec(open("pipeline/gate.py").read().split("def probe")[0].replace("D, R = sys.argv[1], sys.argv[2]", "").replace('meta = json.load(open(f"{D}/meta.json"))', ""), g)
PATS = sum((g[n] for n in ["BAIT", "HATE", "MISINFO", "GRAPHIC"] if n in g), [])

def problems(d):
    out = []
    try:
        for k in ["EP", "R1", "R2", "R3"]:
            segs = d[k]; w = sum(len(s["text"].split()) for s in segs)
            lo, hi = (880, 980) if k == "EP" else (86, 115)
            if not lo <= w <= hi: out.append(f"{k} has {w} words; it must have {lo}-{hi}")
            if not segs[-1]["text"].strip().endswith("?"): out.append(f"{k} must end with a question")
            if segs[0]["text"].lower().startswith("in the year"): out.append(f"{k} hook starts with 'In the year'")
            for s in segs:
                if len(s.get("shots", [])) < 2: out.append(f"{k} segment missing two shots"); break
            mt = d["meta"][k]
            if not 60 <= len(mt["title"]) <= 90: out.append(f"{k} title is {len(mt['title'])} characters; it must be 60-90")
            alltext = " ".join([s["text"] + " " + " ".join(s["shots"]) for s in segs] + [mt["title"], mt["caption"], mt["pinned_comment"]]).lower()
            for p in PATS:
                if re.search(p, alltext): out.append(f"{k} contains a banned pattern {p}")
        if sum(1 for s in d["EP"] if str(s.get("overlay", "")).startswith("ACT")) < 4: out.append("EP needs four ACT overlays")
    except Exception as e:
        out.append(f"bad structure: {e}")
    return out

def factcheck(d):
    script = "\n".join(s["text"] for k in ["EP", "R1", "R2", "R3"] for s in d[k])
    script += "\n" + "\n".join(d["meta"][k]["caption"] + "\n" + d["meta"][k]["pinned_comment"] + "\n" + d["meta"][k]["title"] for k in d["meta"])
    r = ask([{"role": "system", "content": "You are a strict fact-checker. List every factual claim in the SCRIPT (names, dates, numbers, events, causes, superlatives). For each, decide if the SOURCES directly support it. Claims clearly framed as debated/tradition/legend only need the sources to mention that debate or tradition. Return JSON {\"claims\":[{\"claim\":...,\"supported\":true/false,\"note\":...}]}."},
             {"role": "user", "content": "SOURCES:" + text + "\n\nSCRIPT:\n" + script}])
    if not r: return None, []
    bad = [c for c in r.get("claims", []) if not c.get("supported")]
    return r.get("claims", []), bad

report = {"topic": topic, "sources": sources, "rounds": []}
for rnd in range(3):
    probs = problems(draft)
    claims, bad = factcheck(draft) if not probs else ([], [])
    report["rounds"].append({"problems": probs, "claims": len(claims or []), "unsupported": bad})
    log(f"round {rnd}: {len(probs)} problems, {len(bad)} unsupported of {len(claims or [])} claims")
    if not probs and claims and not bad:
        break
    fix = "Revise the JSON to fix ALL of these issues and return the full corrected JSON.\n"
    fix += "\n".join(f"- {p}" for p in probs) + "\n" + "\n".join(f"- Unsupported by the sources, remove or correct: {c['claim']}" for c in bad)
    draft = ask([{"role": "system", "content": RULES}, {"role": "user", "content": "SOURCES:" + text},
                 {"role": "assistant", "content": json.dumps(draft)}, {"role": "user", "content": fix}]) or draft
else:
    report["result"] = "rejected"
    os.makedirs("gen-reports", exist_ok=True)
    json.dump(report, open(f"gen-reports/{target}-{topic['tag']}.json", "w"), indent=1, ensure_ascii=False)
    log("rejected after 3 rounds"); sys.exit(0)

# ---- write the day ----
T = target.isoformat()
D = f"days/{T}" if not TEST else f"gen-test/{T}"
tag = f"{topic['tag'][:3]} • EP. {topic['tag'][4:]}"
meta = {}
for k in ["EP", "R1", "R2", "R3"]:
    mt = draft["meta"][k]
    meta[k] = mkmeta(T, k, mt["title"].strip(), mt["caption"].strip(), mt["hashtags"][:5], mt["pinned_comment"].strip())
parts = {k: [{kk: s[kk] for kk in ("text", "amb", "highlight", "shots", "overlay") if kk in s} for s in draft[k]] for k in ["EP", "R1", "R2", "R3"]}
sys.stdout, real = sys.stderr, sys.stdout
write(D, tag, topic["tag"], parts, meta)
sys.stdout = real
report["result"] = "accepted"
json.dump(report, open(f"{D}/generated.json", "w"), indent=1, ensure_ascii=False)
print(T)
