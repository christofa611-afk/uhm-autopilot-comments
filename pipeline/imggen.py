# usage: imggen.py jobs.json outdir   (jobs: [{"id":..,"prompt":..,"w":..,"h":..,"seed":..}])
import sys, json, os, time, torch
from diffusers import AutoPipelineForText2Image
torch.set_num_threads(os.cpu_count())
jobs=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
pipe=AutoPipelineForText2Image.from_pretrained('/opt/uhm/sdxl-turbo', torch_dtype=torch.bfloat16, variant='fp16')
pipe.set_progress_bar_config(disable=True)
NEG=", photorealistic cinematic film still, 35mm, dramatic lighting, highly detailed, no text"
for j in jobs:
    p=os.path.join(out,j['id']+'.png')
    if os.path.exists(p): continue
    for attempt in range(3):
        try:
            t=time.time()
            g=torch.Generator().manual_seed(j.get('seed',0)+attempt*1000)
            im=pipe(prompt=j['prompt']+NEG, num_inference_steps=j.get('steps',2), guidance_scale=0.0, width=j['w'], height=j['h'], generator=g).images[0]
            im.save(p); print(j['id'], round(time.time()-t,1), flush=True); break
        except Exception as e: print('retry',j['id'],attempt,e,flush=True)
