import json, os
def seg(t,shots,amb,hl=(),ov=None):
    d={"text":t,"amb":amb,"highlight":list(hl),"shots":shots}
    if ov: d["overlay"]=ov
    return d
AI="\n\nVisuals are AI-generated historical reconstructions."
def write(D, tag, sid, parts, meta):
    os.makedirs(D, exist_ok=True)
    for k,segs in parts.items():
        kind="episode" if k=="EP" else "reel"
        json.dump({"id":f"{sid}_{k}","kind":kind,"series_tag":tag,"segments":segs},open(f"{D}/{k}.json","w"),indent=1,ensure_ascii=False)
        print(k, sum(len(s["text"].split()) for s in segs), "words", len(segs), "segs", "ends?" , segs[-1]["text"].strip().endswith("?"))
    json.dump(meta,open(f"{D}/meta.json","w"),indent=1,ensure_ascii=False)
    for k,v in meta.items():
        assert "ai-generated" in v["caption"].lower()
        print(k, "title", len(v["title"]), v["slot_utc"])
def slots(date):
    import datetime
    d=datetime.date.fromisoformat(date); n=d+datetime.timedelta(days=1)
    return {"R1":(f"{d} 14:30",f"{d}T12:30:00Z"),"R2":(f"{d} 18:30",f"{d}T16:30:00Z"),"EP":(f"{d} 21:00",f"{d}T19:00:00Z"),"R3":(f"{n} 01:30",f"{d}T23:30:00Z")}
def m(date,k,title,caption,tags,comment):
    s=slots(date)[k]
    return {"slot_sast":s[0],"slot_utc":s[1],"format":"episode" if k=="EP" else "reel","title":title,"caption":caption+AI,"hashtags":tags,"pinned_comment":comment}
