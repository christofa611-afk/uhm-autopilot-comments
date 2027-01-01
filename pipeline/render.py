#!/usr/bin/env python3
"""Render one video from a script JSON.
usage: render.py script.json workdir out.mp4
Script JSON:
{ "id": "S01E01_R1", "kind": "reel"|"episode", "series_tag": "S01 • EP. 01",
  "segments": [ {"text": "...", "shots": ["prompt", ...], "amb": "wind|sea|fire|crowd|desert|none",
                 "highlight": ["word", ...], "overlay": "optional on-screen card"} ] }
"""
import sys, os, json, math, re, subprocess, wave, random
import numpy as np

S = json.load(open(sys.argv[1])); WD = sys.argv[2]; OUT = sys.argv[3]
os.makedirs(WD, exist_ok=True); os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
REEL = S["kind"] == "reel"
W, H = (1080, 1920) if REEL else (1920, 1080)
GW, GH = (512, 896) if REEL else (896, 512)
FPS = 30
SR = 48000
BIN = os.path.dirname(os.path.abspath(__file__))
VOICE = os.environ.get("UHM_VOICE", "/opt/uhm/voices/en_US-ryan-high.onnx")

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(cmd[:300] + "\n" + r.stderr[-2000:])
    return r

def dur(p):
    return float(sh(f"ffprobe -v error -show_entries format=duration -of csv=p=0 '{p}'").stdout.strip())

# ---------- 1. voiceover per segment ----------
from piper import PiperVoice, SynthesisConfig
voice = PiperVoice.load(VOICE)
cfg = SynthesisConfig(length_scale=float(os.environ.get("UHM_PACE", "1.05")), noise_scale=0.6, noise_w_scale=0.8)
GAP = 0.35
seg_t = []  # (start, end) of speech per segment in final timeline
t = 0.0
vo_parts = []
for i, seg in enumerate(S["segments"]):
    wp = f"{WD}/vo_{i:02d}.wav"
    if not os.path.exists(wp):
        with wave.open(wp, "wb") as w:
            voice.synthesize_wav(seg["text"], w, syn_config=cfg)
    d = dur(wp)
    lead = 0.15 if i == 0 else GAP
    seg_t.append((t + lead, t + lead + d))
    vo_parts.append((wp, lead))
    t = t + lead + d
TOTAL = t + 1.2  # tail
print("voice total", round(TOTAL, 1), flush=True)

# assemble voice track at 48k mono
vo = np.zeros(int(TOTAL * SR) + SR, dtype=np.float32)
for (wp, lead), (st, en) in zip(vo_parts, seg_t):
    sh(f"ffmpeg -y -v error -i '{wp}' -ar {SR} -ac 1 -f f32le '{wp}.raw'")
    a = np.fromfile(wp + ".raw", dtype=np.float32)
    s = int(st * SR); vo[s:s + len(a)] += a[: len(vo) - s]
vo = vo[: int(TOTAL * SR)]

# ---------- 2. synthesized score + ambience (royalty-free, generated here) ----------
rng = np.random.default_rng(abs(hash(S["id"])) % (2**32))
n = len(vo); tt = np.arange(n) / SR
def brown(nn):
    w = rng.standard_normal(nn).astype(np.float32)
    b = np.cumsum(w).astype(np.float64); c = np.concatenate([[0], np.cumsum(b)]); k = 4801
    ma = (c[k:] - c[:-k]) / k; ma = np.concatenate([np.full(k//2, ma[0]), ma, np.full(len(b)-len(ma)-k//2, ma[-1])])
    b = (b - ma).astype(np.float32); return b / (np.abs(b).max() + 1e-9)
# score: minor drone (D2, A2, F3) with slow swells + heartbeat-like low pulse
root = 73.42
drone = (np.sin(2*np.pi*root*tt) + 0.6*np.sin(2*np.pi*root*1.5*tt) + 0.35*np.sin(2*np.pi*root*2.4*tt + 0.5*np.sin(2*np.pi*0.1*tt)))
drone *= 0.55 + 0.45*np.sin(2*np.pi*tt/11.0)**2
pulse = np.zeros(n, dtype=np.float32)
period = 1.6
for k in range(int(TOTAL/period)):
    s = int(k*period*SR); L = int(0.25*SR)
    if s+L < n:
        env = np.exp(-np.linspace(0, 8, L)); pulse[s:s+L] += (np.sin(2*np.pi*55*np.arange(L)/SR)*env).astype(np.float32)
score = drone/ np.abs(drone).max() * 0.8 + pulse*0.5
# ambience per segment
amb = np.zeros(n, dtype=np.float32)
base_noise = brown(n)
for seg, (st, en) in zip(S["segments"], seg_t):
    kind = seg.get("amb", "wind")
    a0 = max(0, int((st-0.3)*SR)); a1 = min(n, int((en+GAP)*SR)); L = a1 - a0
    if L <= 0 or kind == "none": continue
    x = base_noise[a0:a1].copy(); lt = np.arange(L)/SR
    if kind in ("wind", "desert"):
        x *= 0.5 + 0.5*np.sin(2*np.pi*0.13*lt + rng.uniform(0, 6))**2
    elif kind == "sea":
        x *= 0.25 + 0.75*np.maximum(0, np.sin(2*np.pi*0.11*lt))**3
    elif kind == "fire":
        crack = np.zeros(L, dtype=np.float32); idx = rng.integers(0, L, int(L/SR*14))
        crack[idx] = rng.uniform(0.3, 1, len(idx)); crack = np.convolve(crack, np.exp(-np.linspace(0, 6, 200)).astype(np.float32), "same")
        x = x*0.4 + crack*rng.standard_normal(L).astype(np.float32)*0.6
    elif kind == "crowd":
        x = x*0.6 + 0.4*np.sin(2*np.pi*rng.uniform(180, 260)*lt)*np.maximum(0, base_noise[a0:a1])
    fade = np.minimum(1, np.minimum(lt/0.4, (L/SR-lt)/0.4))
    amb[a0:a1] += x*fade
score_db, amb_db = -26.0, -30.0
def db(x): return 10**(x/20)
vo_rms = np.sqrt(np.mean(vo[vo != 0]**2)) if np.any(vo) else 0.1
mix_bed = score/ (np.sqrt(np.mean(score**2))+1e-9) * vo_rms*db(score_db+3) + amb/(np.sqrt(np.mean(amb**2))+1e-9)*vo_rms*db(amb_db+3)
fade_out = np.minimum(1, (TOTAL - tt)/1.0); mix_bed *= np.clip(fade_out, 0, 1)
mix = vo + mix_bed
mix.astype(np.float32).tofile(f"{WD}/mix.raw")
# two-pass loudnorm to -14 LUFS
r = subprocess.run(f"ffmpeg -y -v info -f f32le -ar {SR} -ac 1 -i {WD}/mix.raw -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -", shell=True, capture_output=True, text=True)
js = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}")+1])
sh(f"ffmpeg -y -v error -f f32le -ar {SR} -ac 1 -i {WD}/mix.raw -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,aresample={SR} -ac 2 -c:a pcm_s16le {WD}/audio.wav")

# ---------- 3. shot plan: a cut every 3-5 s ----------
shots = []  # (prompt, start, end, amb)
for si, (seg, (st, en)) in enumerate(zip(S["segments"], seg_t)):
    s0 = 0.0 if si == 0 else shots[-1][2]
    s1 = (seg_t[si+1][0] - 0.05) if si + 1 < len(seg_t) else TOTAL
    span = s1 - s0
    k = max(1, round(span / 3.8))
    prompts = seg["shots"]
    for j in range(k):
        shots.append((prompts[j % len(prompts)], s0 + span*j/k, s0 + span*(j+1)/k, seg.get("amb", "wind"), j // len(prompts)))
jobs, seen = [], {}
for idx, (p, a, b, ambk, rep) in enumerate(shots):
    key = (p, rep)
    if key not in seen:
        seen[key] = f"img_{len(seen):03d}"
        jobs.append({"id": seen[key], "prompt": p, "w": GW, "h": GH, "seed": 1000 + len(seen) * 7 + rep * 31})
json.dump(jobs, open(f"{WD}/imgjobs.json", "w"))
AIVIDEO = os.environ.get("UHM_VISUAL", "aivideo") == "aivideo"
if AIVIDEO:  # real AI video for every shot (free, local AnimateDiff-Lightning); stills are the fallback
    _fast = ('avx512_bf16' in open('/proc/cpuinfo').read()) or ('amx_bf16' in open('/proc/cpuinfo').read())
    _a, _b = (320, 576) if _fast else (256, 448)   # smaller clips on CPUs without fast bf16; upscaled later
    vjobs = [dict(j, w=(_a if REEL else _b), h=(_b if REEL else _a)) for j in jobs]
    json.dump(vjobs, open(f"{WD}/vidjobs.json", "w"))
    try: sh(f"python3 -W ignore {BIN}/aivid_batch.py {WD}/vidjobs.json {WD}/vid")
    except Exception as e: print("aivideo batch error, falling back where missing:", e)
missing = [j for j in jobs if not (AIVIDEO and os.path.exists(f"{WD}/vid/{j['id']}.mp4"))]
if missing:
    json.dump(missing, open(f"{WD}/imgjobs.json", "w"))
    sh(f"python3 -W ignore {BIN}/imggen.py {WD}/imgjobs.json {WD}/img")

# ---------- 4. animate each shot (push-in / pull-out / pans / tilt + grain, vignette, flicker) ----------
motions = ["in", "pan_r", "out", "pan_l", "in_up", "tilt"]
sys.path.insert(0, BIN); import anim  # 2.5D depth parallax + atmosphere (dust, embers, fog, firelight)
clips = []
for idx, (p, a, b, ambk, rep) in enumerate(shots):
    img = f"{WD}/img/{seen[(p, rep)]}.png"
    nf = max(2, int(round((b - a) * FPS)))
    out = f"{WD}/clip_{idx:03d}.mp4"
    vsrc = f"{WD}/vid/{seen[(p, rep)]}.mp4"
    if not os.path.exists(out) and os.path.exists(vsrc):
        # AI clip: motion-interpolate 8->30 fps, stretch to the shot length, upscale, grade, grain
        d = (b - a); src_d = dur(vsrc) or 2.0   # 16 frames = 2.0 s, 12 frames = 1.5 s
        flick = ",eq=brightness='0.03*sin(2*PI*t*1.7)':eval=frame" if ambk == "fire" else ""
        vf = (f"minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,setpts={d/src_d:.4f}*PTS,"
              f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,eq=saturation=1.05:contrast=1.04{flick},"
              f"noise=alls=4:allf=t,vignette=PI/5,fps={FPS},format=yuv420p")
        sh(f"ffmpeg -y -v error -i '{vsrc}' -vf \"{vf}\" -frames:v {nf} -c:v libx264 -preset veryfast -crf 18 '{out}'")
        if rep % 2 == 1:  # reused prompt: play it mirrored so repeats don't look identical
            sh(f"ffmpeg -y -v error -i '{out}' -vf hflip -c:v libx264 -preset veryfast -crf 18 '{out}.f.mp4' && mv '{out}.f.mp4' '{out}'")
    if not os.path.exists(out):
        anim.animate(img, out, W, H, nf, FPS, motions[idx % len(motions)], ambk, 1000 + idx)
    clips.append(out)
with open(f"{WD}/clips.txt", "w") as f:
    for c in clips: f.write(f"file '{c}'\n")
sh(f"ffmpeg -y -v error -f concat -safe 0 -i {WD}/clips.txt -c copy {WD}/video_raw.mp4")

# ---------- 5. middle-third burned captions (white + gold highlights) ----------
def ts(x):
    x = max(0, x); h = int(x//3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
fs = 74 if REEL else 64
ass = [
"[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "",
"[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
f"Style: Cap,DejaVu Sans,{fs},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,1,0,0,0,100,100,0,0,1,5,2,5,80,80,0,1",
f"Style: Tag,DejaVu Sans,{40 if REEL else 36},&H0040C8FF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,2,0,3,10,0,7,50,50,{150 if REEL else 50},1",
f"Style: AI,DejaVu Sans,{26 if REEL else 24},&H00E0E0E0,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,3,6,0,1,40,40,{230 if REEL else 40},1",
f"Style: Card,DejaVu Sans,{60 if REEL else 54},&H0040C8FF,&H00FFFFFF,&H00000000,&HA0000000,1,0,0,0,100,100,1,0,3,18,0,8,60,60,{560 if REEL else 120},1",
"", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
GOLD = "{\\c&H40C8FF&}"; WHITE = "{\\c&HFFFFFF&}"
HOOK = (S.get("hook_text") or "").strip()  # hook test version B: one full line held for HOOK_S
HOOK_S = 3.0 if HOOK else 0.0
if HOOK:
    ass.append(f"Dialogue: 1,{ts(0)},{ts(HOOK_S)},Cap,,0,0,0,,{{\\fad(0,60)}}{HOOK.upper() if REEL else HOOK}")
for seg, (st, en) in zip(S["segments"], seg_t):
    hl = {h.lower().strip(".,") for h in seg.get("highlight", [])}
    words = seg["text"].split()
    chunks, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(cur) >= (3 if REEL else 5) or re.search(r"[.!?;:—]$", w_):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    total_chars = sum(len(" ".join(c)) for c in chunks)
    t0 = st
    for c in chunks:
        d = (en - st) * len(" ".join(c)) / total_chars
        parts = []
        for w_ in c:
            bare = w_.lower().strip(".,!?;:—\"'")
            is_hl = bare in hl or re.fullmatch(r"\d[\d,]*s?", bare) is not None
            parts.append((GOLD + w_ + WHITE) if is_hl else w_)
        txt = " ".join(parts)
        if REEL: txt = txt.upper()
        a0, a1 = max(t0, HOOK_S), t0 + d
        if a1 > a0 and (a0 == t0 or a1 - a0 > 0.25):
            ass.append(f"Dialogue: 1,{ts(a0)},{ts(a1)},Cap,,0,0,0,,{{\\fad(60,40)}}{txt}")
        t0 += d
    if seg.get("overlay"):
        ass.append(f"Dialogue: 2,{ts(st)},{ts(min(en, st+3.5))},Card,,0,0,0,,{{\\fad(150,150)}}{seg['overlay']}")
ass.append(f"Dialogue: 3,{ts(0)},{ts(TOTAL)},Tag,,0,0,0,,{S['series_tag']}")
ass.append(f"Dialogue: 3,{ts(0)},{ts(TOTAL)},AI,,0,0,0,,AI-generated historical reconstruction")
open(f"{WD}/caps.ass", "w").write("\n".join(ass) + "\n")
RATE, BUF = ("6M", "12M") if REEL else ("2000k", "4M")  # keeps every file under the 100 MB hosting cap
sh(f"ffmpeg -y -v error -i {WD}/video_raw.mp4 -i {WD}/audio.wav -vf \"ass={WD}/caps.ass\" -map 0:v -map 1:a "
   f"-c:v libx264 -preset medium -crf 21 -maxrate {RATE} -bufsize {BUF} -profile:v high -pix_fmt yuv420p -r {FPS} -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart '{OUT}'")
print(json.dumps({"out": OUT, "duration": round(dur(OUT), 2), "shots": len(shots), "images": len(jobs)}))
