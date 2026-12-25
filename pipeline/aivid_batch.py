# Free local AI video for every shot: AnimateDiff-Lightning 4-step on epiCRealism (CPU, bf16).
# usage: aivid_batch.py jobs.json outdir   (jobs: [{"id","prompt","w","h","seed"}]) -> outdir/<id>.mp4 (16 frames @8fps)
import sys, os, json, time, torch
from diffusers import AnimateDiffPipeline, MotionAdapter, EulerDiscreteScheduler
from diffusers.utils import export_to_video
from safetensors.torch import load_file
torch.set_num_threads(os.cpu_count())
_fl = open('/proc/cpuinfo').read()
FAST_BF16 = ('avx512_bf16' in _fl) or ('amx_bf16' in _fl)
DT = torch.bfloat16 if FAST_BF16 else torch.float32   # bf16 is emulated (about 3x slower) on CPUs without avx512_bf16/AMX
NF = int(os.environ.get('UHM_AV_FRAMES', '16' if FAST_BF16 else '12'))
print('aivid dtype', DT, 'frames', NF, flush=True)
jobs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
ad = MotionAdapter(); ad.load_state_dict(load_file('/opt/uhm/adl/animatediff_lightning_4step_diffusers.safetensors'))
pipe = AnimateDiffPipeline.from_pretrained('/opt/uhm/epic', motion_adapter=ad, torch_dtype=DT)
pipe.scheduler = EulerDiscreteScheduler.from_config(pipe.scheduler.config, timestep_spacing="trailing", beta_schedule="linear")
pipe.vae.enable_slicing(); pipe.set_progress_bar_config(disable=True)
STY = ", cinematic documentary film shot, photorealistic, natural motion, dramatic light, 35mm"
NEG = "text, watermark, logo, blurry, deformed, modern clothing, cartoon"
for j in jobs:
    p = os.path.join(out, j["id"] + ".mp4")
    if os.path.exists(p): continue
    for attempt in range(3):
        try:
            t = time.time()
            r = pipe(prompt=j["prompt"] + STY, negative_prompt=NEG, guidance_scale=1.0, num_inference_steps=4,
                     num_frames=NF, width=j["w"], height=j["h"], generator=torch.Generator().manual_seed(j.get("seed", 0) + attempt * 977))
            export_to_video(r.frames[0], p, fps=8); print(j["id"], round(time.time() - t, 1), flush=True); break
        except Exception as e: print("retry", j["id"], attempt, e, flush=True)
