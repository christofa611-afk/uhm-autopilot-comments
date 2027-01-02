import sys,json,re,glob
g={}; exec(open('pipeline/gate.py').read().split('def probe')[0].replace('D, R = sys.argv[1], sys.argv[2]','').replace('meta = json.load(open(f"{D}/meta.json"))',''),g); globals().update(g)
src=open('pipeline/gate.py').read()
pats=[]
for name in ['BAIT','HATE','MISINFO','GRAPHIC']: pats+=eval(name)
for D in sys.argv[1:]:
  meta=json.load(open(f"{D}/meta.json")); bad=[]
  for k,m in meta.items():
    s=json.load(open(f"{D}/{k}.json"))
    t=" ".join([x["text"] for x in s["segments"]]+[" ".join(x["shots"]) for x in s["segments"]]+[m["title"],m["caption"],m["pinned_comment"]]).lower()
    for p in pats:
      if re.search(p,t): bad.append((k,p))
    if any(s["segments"][0]["text"].lower().startswith(x) for x in SLOW): bad.append((k,'slow'))
    if not s["segments"][-1]["text"].strip().endswith("?"): bad.append((k,'?'))
    if not 60<=len(m["title"])<=90: bad.append((k,'title'))
    if s["kind"]=="episode" and not re.search(r"documented|record|source|wrote"," ".join(x["text"] for x in s["segments"]).lower()): bad.append((k,'no documented source named'))
  print(D.split('/')[-1], 'OK' if not bad else bad)