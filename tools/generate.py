"""Write the next new day with a free Gemini API key, grounded in Wikipedia, then check it:
policy patterns, structure, growth rules (hook gate), a near-copy check against every earlier day,
and a second-pass fact check of every claim against the sources. Up to 3 revision rounds.
usage: generate.py [--test]   prints the date it wrote, or nothing (the reserve fallback then runs).
Needs the repository secret GEMINI_API_KEY (free tier). Never publishes anything itself."""
import json, os, re, sys, glob, datetime, urllib.request, urllib.parse
sys.path.insert(0, "writer")
from common import write, m as mkmeta
TEST = "--test" in sys.argv or "--propose" in sys.argv
KEY = os.environ.get("GEMINI_API_KEY", "").strip()
API = "https://generativelanguage.googleapis.com/v1beta/openai"
if not KEY:
    print("GEMINI_API_KEY is not set; no new day written", file=sys.stderr); sys.exit(0)
now = datetime.datetime.now(datetime.timezone.utc)

def log(*a): print(*a, file=sys.stderr)

# ---- sources ----
def wiki(title):
    q = urllib.parse.urlencode({"action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1, "titles": title, "format": "json"})
    req = urllib.request.Request("https://en.wikipedia.org/w/api.php?" + q, headers={"User-Agent": "uhm-history-bot/1.0 (GitHub Actions)"})
    pages = json.load(urllib.request.urlopen(req, timeout=60))["query"]["pages"]
    for pg in pages.values():
        if pg.get("extract"): return pg["title"], pg["extract"]
    return None, ""

def models():
    try:
        req = urllib.request.Request(API + "/models", headers={"Authorization": f"Bearer {KEY}"})
        ids = [m["id"].split("/")[-1] for m in json.load(urllib.request.urlopen(req, timeout=60))["data"]]
    except Exception as e:
        log("model list failed", str(e)[:200]); ids = []
    def score(i):
        v = re.search(r"gemini-(\d+(?:\.\d+)?)", i)
        return (float(v.group(1)) if v else 0, "flash" in i)
    good = [i for i in ids if re.fullmatch(r"gemini-\d+(\.\d+)?-(flash|pro|flash-lite)(-latest)?", i)]
    good = sorted(good, key=score, reverse=True)
    return ([i for i in good if i.endswith("flash")][:3] + [i for i in good if i.endswith("pro")][:1] + [i for i in good if "lite" in i][:1]) or ["gemini-2.5-flash", "gemini-2.0-flash"]
MODELS = models()
log("models", MODELS)

import time
def ask(messages, want_json=True, strong=False):
    for attempt in range(4):  # free-tier models are sometimes busy (503): wait and try again
        if attempt: time.sleep(45 * attempt)
        r = ask_once(messages, want_json, strong)
        if r is not None: return r
    return None

def ask_once(messages, want_json=True, strong=False):
    for model in MODELS:
        if strong and "lite" in model: continue  # the fact check never runs on the smallest model
        body = {"model": model, "messages": messages, "temperature": 0.3}
        if want_json: body["response_format"] = {"type": "json_object"}
        req = urllib.request.Request(API + "/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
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


# ---- which date and topic ----
days = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob("days/*/meta.json") if not os.path.basename(os.path.dirname(p)).startswith("test-"))
# earliest date from tomorrow on with no folder (fills a gap left by a rejected day first)
target = now.date() + datetime.timedelta(days=1)
while target.isoformat() in days:
    target += datetime.timedelta(days=1)
if not TEST and datetime.datetime.combine(target, datetime.time(23, 30), datetime.timezone.utc) > now + datetime.timedelta(days=27):
    sys.exit(0)
used = set()
for p in glob.glob("days/*/EP.json"):
    used.add(json.load(open(p)).get("id", "").split("_")[0])
topics = json.load(open("plans/topics.json"))
todo = [t for t in topics if t["tag"] not in used]
def propose(n=1):
    """The written list has run out: have the model propose the next topic, then keep it only if its
    Wikipedia articles exist with enough text and it does not repeat an earlier topic or episode."""
    past = [t["title"] for t in topics] + [json.load(open(p))["EP"]["title"].split("|")[0].strip() for p in glob.glob("days/*/meta.json")]
    used_wiki = {w.lower() for t in topics for w in t["wiki"][:1]}
    last = topics[-1]; sn, en = int(last["tag"][1:3]), int(last["tag"][4:6])
    sn, en = (sn + 1, 1) if en >= 14 else (sn, en + 1)
    season = last["season"] if en > 1 else None
    for _ in range(4):
        r = ask([{"role": "system", "content": "You plan episodes for a Facebook history documentary page about African history. Pillars: pre-colonial African kingdoms and cities; how the Atlantic and Indian Ocean slave trades began and were ended (mechanisms, treaties, money and resistance only, never brutality); survival decisions; unsolved historical mysteries. Propose ONE new episode topic that is well documented on English Wikipedia and is NOT the same subject as any past title. Return JSON {\"title\": short episode title, \"season\": season name (reuse the given one if provided), \"wiki\": [3 exact English Wikipedia article titles, main subject first], \"angle\": one sentence}."},
                 {"role": "user", "content": f"Season name: {season or 'new season, invent a short name'}\nPast titles:\n" + "\n".join(past[-150:])}])
        if not r or not r.get("wiki"): continue
        t = {"tag": f"S{sn:02d}E{en:02d}", "season": season or r.get("season", "Untold Africa"), "title": r["title"], "wiki": r["wiki"][:3], "angle": r.get("angle", "")}
        if t["wiki"][0].lower() in used_wiki or any(difflib.SequenceMatcher(None, t["title"].lower(), x.lower()).ratio() > 0.7 for x in past):
            log("proposed topic repeats an earlier one", t["title"]); continue
        total = 0
        for w in t["wiki"]:
            try: total += len(wiki(w)[1])
            except Exception: pass
        if total < 6000:
            log("proposed topic has too little source text", t["title"]); continue
        topics.append(t); json.dump(topics, open("plans/topics.json", "w"), indent=1, ensure_ascii=False)
        log("new topic", t["tag"], t["title"]); return [t]
    return []
import difflib
if "--propose" in sys.argv:  # test the topic proposer only
    print(json.dumps(propose(), ensure_ascii=False)); sys.exit(0)
if not todo:
    todo = propose()
    if not todo:
        log("topic list finished and no new topic passed"); sys.exit(0)
# a topic rejected twice, or without enough sources, is passed over so the list never stalls
rej = {}
for f in glob.glob("gen-reports/*.json"):
    tg = os.path.basename(f)[:-5].split("-")[-1]; rej[tg] = rej.get(tg, 0) + 1
todo = [t for t in todo if rej.get(t["tag"], 0) < 2]
topic, sources, text = None, [], ""
for cand in todo[:4]:
    sources, text = [], ""
    for w in cand["wiki"]:
        try:
            t, ex = wiki(w)
        except Exception as e:
            log("wiki failed", w, e); continue
        if ex:
            ex = re.split(r"\n== (See also|References|Notes|Further reading|External links) ==", ex)[0]
            sources.append(f"https://en.wikipedia.org/wiki/{urllib.parse.quote(t.replace(' ', '_'))}")
            text += f"\n\n### SOURCE: {t}\n{ex[:14000]}"
    if len(text) >= 2000:
        topic = cand; break
    log("not enough source text for", cand["tag"])
if not topic:
    log("no topic with enough sources"); sys.exit(0)
rest = [t for t in todo if t is not topic]
nxt = rest[0]["title"] if rest else None
prev_title = None
for p in sorted(glob.glob("days/*/meta.json"), reverse=True):
    prev_title = json.load(open(p))["EP"]["title"].split("|")[0].strip(); break

# learning from the Page's own results (after the hook test ends): openings that held viewers best
LEARN = ""
try:
    perf = json.load(open("plans/performance.json"))["rows"]
    good = [r for r in perf if (r.get("plays") or 0) >= 20 and r.get("rate15") is not None]
    if now.date() >= datetime.date(2027, 1, 19) and len(good) >= 20:
        top = sorted(good, key=lambda r: r["rate15"], reverse=True)[:5]
        LEARN = "\nOPENINGS THAT HELD VIEWERS BEST ON THIS PAGE (style reference only; never copy their words or facts):\n" + "\n".join(f"- {r['hook']}" for r in top)
except Exception:
    pass

RULES = f"""You write scripts for a Facebook history documentary page, "Untold History Mysteries". Audience: viewers in the United States first, then Canada, African countries, the Caribbean, the UK, Brazil and other countries with Black communities.
AUDIENCE RULES
- Write about the history. Never tell viewers what race they are or assume it.
- Say "enslaved people", never "slaves" as a noun for people.
- Link a story to the Americas only when the SOURCES state the link.
- American spelling. Give distances and weights in miles, feet and pounds first, metric second in brackets.
- Titles lead with a name or place a US viewer could recognize or search.
- Every caption's FIRST line names where it happened with the modern country, e.g. "Kongo, in today's Angola and DR Congo.".
Episode {topic['tag']} ("{topic['season']}"): {topic['title']}. Angle: {topic['angle']}.
Previous episode: {prev_title or 'none'}. Next episode teaser: {nxt or 'the next story'}.{LEARN}

HARD RULES
- No embellishment: never invent sensory details, motives, feelings, quantities, routes or actions to make a scene vivid. Drama comes from the documented facts and the open questions, not from added detail. Every sentence must be a close paraphrase of something the SOURCES state, or a clearly marked question or "historians debate".
- Use ONLY facts stated in the SOURCES below. Do not add any fact, number, name or date that is not in the SOURCES. If the sources disagree or say something is uncertain, say "debated" or "tradition says".
- No graphic violence, injuries, blood, torture, chains, nudity or cruelty, in words or in visual prompts. Describe conflict through decisions, politics and outcomes.
- No engagement bait (never "like", "share", "comment", "follow", "tag"). No hate. No sensational false claims.
- Hook gate: before writing, draft 5 different opening hooks for EACH video (silent-autoplay friendly: vivid, concrete, no spoiler, no cheap clickbait) and put them in "hooks"; open each video with the strongest one. The first sentence is a 3-second hook that starts straight in the scene, never with "In the year" or any preamble.
- First 5 seconds: every video opens inside the most gripping moment (a person, a decision, a mystery) with a concrete image; no greeting, no context-setting, no date dump.
- Bingeable series: the EP briefly links to the previous episode in Act One ("last time...") and ends with a teaser of the next episode that leaves a specific unanswered question, then the final question.
- Retention: in the EP, bring a new revelation or turn at least every 5 segments (about every 30-45 seconds). End on irony, a takeaway or a natural question.
- Original and transformative: tell this story in a fresh way; do not reuse sentences or the structure of earlier episodes.
- Every video ends with an open question as its final sentence, ending with "?".

OUTPUT: one JSON object:
{{
 "EP": [segments],  "R1": [segments], "R2": [segments], "R3": [segments],
 "hooks": {{"EP": [5 strings], "R1": [5], "R2": [5], "R3": [5]}},
 "meta": {{"EP": {{"title":..., "caption":..., "hashtags":[...], "pinned_comment":...}}, "R1": {{...}}, "R2": {{...}}, "R3": {{...}}}}
}}
Each segment: {{"text": narration of 24-32 words, "shots": [two short visual prompts for an AI video model: place, objects, era, light, camera; no text, no gore], "amb": "wind" or "fire", "highlight": [2-3 words or short phrases copied exactly from text], "overlay": optional}}.
- EP: 32 to 34 segments, 880 to 950 words in total, in 4 acts. Put "overlay": "ACT ONE • <3-4 WORD NAME>" on the first segment of each act (ACT ONE..ACT FOUR) and "NEXT • <NAME>" on the teaser segment. Segment 2 or 3 names the sources in plain words. End with the teaser then the final question.
- R1, R2, R3: each 9 to 10 segments, 90 to 110 words total, each a different angle from the episode, last segment says "Full story in Season {int(topic['tag'][1:3])}, Episode {int(topic['tag'][4:])}." then the question. Each Reel must make a viewer want the full episode: open on its most surprising moment and stop before the answer.
- Titles: 65 to 88 characters, start with a searchable name/place, end with " | {topic['tag'][:3]} EP{topic['tag'][4:]}".
- Captions: 2-4 short lines summarising, then "Documented: ..." naming the sources' evidence and, if any, "Debated: ...", then a blank line and the question. Do NOT add any AI disclosure; it is added automatically.
- hashtags: at most 5, in this order: #BlackHistory, #AfricanHistory, one modern country tag the story really covers (leave it out if none), one topic tag, #UntoldHistory. Use #BlackHistoryMonth (in place of the topic tag) only in February and only when the story fits it.
- pinned_comment: one extra sourced fact and the next episode name. No questions to the audience.
"""

draft = ask([{"role": "system", "content": RULES}, {"role": "user", "content": "SOURCES:" + text}])
if not draft: sys.exit(0)

# ---- automatic checks ----
g = {}
exec(open("pipeline/gate.py").read().split("def probe")[0].replace("D, R = sys.argv[1], sys.argv[2]", "").replace('meta = json.load(open(f"{D}/meta.json"))', ""), g)
PATS = sum((g[n] for n in ["BAIT", "HATE", "MISINFO", "GRAPHIC"] if n in g), [])

import difflib
def grams(t, n=6):
    w = re.findall(r"[a-z']+", t.lower()); return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}
OLD = []
for p in glob.glob("days/*/meta.json"):
    dd = os.path.dirname(p)
    try:
        mt = json.load(open(p)); txt = " ".join(x["text"] for k in ("EP", "R1", "R2", "R3") for x in json.load(open(f"{dd}/{k}.json"))["segments"])
        OLD.append((dd, [mt[k]["title"].split("|")[0].strip().lower() for k in mt], grams(txt)))
    except Exception:
        pass
def nearcopy(d):
    out = []
    txt = " ".join(x["text"] for k in ("EP", "R1", "R2", "R3") for x in d[k]); g = grams(txt)
    titles = [d["meta"][k]["title"].split("|")[0].strip().lower() for k in ("EP", "R1", "R2", "R3")]
    for dd, ot, og in OLD:
        if g and len(g & og) / len(g) > 0.08: out.append(f"too similar to earlier day {dd}: rewrite in fresh words")
        for t in titles:
            if any(difflib.SequenceMatcher(None, t, x).ratio() > 0.8 for x in ot): out.append(f"title '{t}' is too close to one used on {dd}")
    return out[:5]

def problems(d):
    out = []
    try:
        for k in ["EP", "R1", "R2", "R3"]:
            segs = d[k]; w = sum(len(s["text"].split()) for s in segs)
            lo, hi = (880, 980) if k == "EP" else (86, 115)
            if not lo <= w <= hi: out.append(f"{k} has {w} words; it must have {lo}-{hi}")
            if not segs[-1]["text"].strip().endswith("?"): out.append(f"{k} must end with a question")
            if segs[0]["text"].lower().startswith("in the year"): out.append(f"{k} hook starts with 'In the year'")
            if k == "EP" and not re.search(r"documented|record|source|wrote", " ".join(s["text"] for s in segs).lower()): out.append("EP must name its sources in the narration (say 'Our sources are ...' or 'records show')")
            for s in segs:
                if len(s.get("shots", [])) < 2: out.append(f"{k} segment missing two shots"); break
            mt = d["meta"][k]
            if not 60 <= len(mt["title"]) <= 90: out.append(f"{k} title is {len(mt['title'])} characters; it must be 60-90")
            alltext = " ".join([s["text"] + " " + " ".join(s["shots"]) for s in segs] + [mt["title"], mt["caption"], mt["pinned_comment"]]).lower()
            for p in PATS:
                if re.search(p, alltext): out.append(f"{k} contains a banned pattern {p}")
        if sum(1 for s in d["EP"] if str(s.get("overlay", "")).startswith("ACT")) < 4: out.append("EP needs four ACT overlays")
        for k in ["EP", "R1", "R2", "R3"]:
            if len(d.get("hooks", {}).get(k, [])) < 5: out.append(f"hooks: give 5 candidate hooks for {k}")
        out += nearcopy(d)
    except Exception as e:
        out.append(f"bad structure: {e}")
    return out

MIN_CLAIMS = 40
def factcheck(d):
    for _ in range(2):
        claims, bad = factcheck_once(d)
        if claims: return claims, bad
    return None, []

def factcheck_once(d):
    script = "\n".join(s["text"] for k in ["EP", "R1", "R2", "R3"] for s in d[k])
    script += "\n" + "\n".join(d["meta"][k]["caption"] + "\n" + d["meta"][k]["pinned_comment"] + "\n" + d["meta"][k]["title"] for k in d["meta"])
    r = ask([{"role": "system", "content": "You are a strict fact-checker. List every factual claim in the SCRIPT (names, dates, numbers, events, causes, superlatives), at least one per sentence; do not skip or merge sentences. For each, decide if the SOURCES directly support it. Claims clearly framed as debated/tradition/legend only need the sources to mention that debate or tradition. Mark as unsupported: anything stated as certain that the sources (or the script's own Debated lines) treat as uncertain, and embellished absolutes or durations (every, never, for centuries, completely, untouched) that the sources do not state. Return JSON {\"claims\":[{\"claim\":...,\"supported\":true/false,\"note\":...}]}."},
             {"role": "user", "content": "SOURCES:" + text + "\n\nSCRIPT:\n" + script}], strong=True)
    if not r: return None, []
    if len(r.get("claims", [])) < MIN_CLAIMS:
        return None, []  # the check skipped too much of the script: not a pass
    return r.get("claims", []), [c for c in r.get("claims", []) if not c.get("supported")]

report = {"topic": topic, "sources": sources, "rounds": []}
for rnd in range(5):
    probs = problems(draft)
    claims, bad = factcheck(draft) if not probs else ([], [])
    report["rounds"].append({"problems": probs, "claims": len(claims or []), "unsupported": bad})
    log(f"round {rnd}: {len(probs)} problems, {len(bad)} unsupported of {len(claims or [])} claims")
    if not probs and claims and not bad:
        break
    fix = "Revise the JSON to fix ALL of these issues and return the full corrected JSON.\n"
    fix += "\n".join(f"- {p}" for p in probs) + "\n" + "\n".join(f"- Unsupported by the sources: {c['claim']} ({c.get('note', '')[:200]}). Delete it, or replace it with a sentence that closely paraphrases a specific source sentence. Keep the word counts in range." for c in bad)
    draft = ask([{"role": "system", "content": RULES}, {"role": "user", "content": "SOURCES:" + text},
                 {"role": "assistant", "content": json.dumps(draft)}, {"role": "user", "content": fix}]) or draft
else:
    report["result"] = "rejected"
    os.makedirs("gen-reports", exist_ok=True)
    json.dump(report, open(f"gen-reports/{target}-{topic['tag']}.json", "w"), indent=1, ensure_ascii=False)
    log("rejected after 5 rounds"); sys.exit(0)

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
