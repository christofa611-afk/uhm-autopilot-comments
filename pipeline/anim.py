"""2.5D parallax animator: depth map (Depth Anything V2) + layered camera motion + atmospheric particles.
Used by render.py: animate(img_path, out_path, W, H, nframes, fps, motion, amb, seed)"""
import numpy as np, cv2, subprocess, torch
from PIL import Image

_depth = None
def depth_map(img):
    global _depth
    if _depth is None:
        from transformers import pipeline
        _depth = pipeline("depth-estimation", model="/opt/uhm/depth", device="cpu")
    d = np.array(_depth(img)["depth"], dtype=np.float32)
    d = cv2.resize(d, img.size, interpolation=cv2.INTER_CUBIC)
    d = (d - d.min()) / (d.max() - d.min() + 1e-6)          # 1 = near
    return cv2.GaussianBlur(d, (0, 0), 3)

def _ease(x):
    return x * x * (3 - 2 * x)

def animate(img_path, out_path, W, H, n, fps, motion, amb, seed):
    rng = np.random.default_rng(seed)
    src = Image.open(img_path).convert("RGB")
    # work canvas 12% larger than output so motion never shows edges
    cw, ch = int(W * 1.12), int(H * 1.12)
    big = src.resize((cw, ch), Image.LANCZOS)
    dep = cv2.resize(depth_map(src), (cw, ch), interpolation=cv2.INTER_CUBIC)
    img = np.asarray(big, dtype=np.float32)
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    ox, oy = (cw - W) / 2, (ch - H) / 2
    # camera path: (pan_x, pan_y in px of canvas, zoom start->end, parallax strength)
    P = {"in": (0, 0, 1.00, 1.09, 0.025), "out": (0, 0, 1.09, 1.00, 0.025),
         "pan_r": (1, 0, 1.04, 1.06, 0.035), "pan_l": (-1, 0, 1.04, 1.06, 0.035),
         "in_up": (0, -1, 1.00, 1.07, 0.03), "tilt": (0, 1, 1.03, 1.05, 0.03)}[motion]
    dx_dir, dy_dir, z0, z1, par = P
    # particles: dust motes (all scenes) or embers (fire) or spray (sea)
    npart = {"fire": 70, "sea": 50}.get(amb, 45)
    px = rng.uniform(0, W, npart); py = rng.uniform(0, H, npart)
    pr = rng.uniform(1.0, 3.2, npart) * (W / 1080); pa = rng.uniform(0.12, 0.45, npart)
    vx = rng.normal(0.25, 0.35, npart); vy = (rng.uniform(-1.6, -0.5, npart) if amb == "fire" else rng.normal(0.15, 0.25, npart))
    pcol = np.array([255, 170, 80], np.float32) if amb == "fire" else np.array([255, 240, 215], np.float32)
    # slow fog: two low-res noise fields drifting
    fog_on = amb in ("sea", "wind", "desert")
    if fog_on:
        f1 = cv2.resize(rng.random((12, 7)).astype(np.float32), (W * 2, H), interpolation=cv2.INTER_CUBIC)
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
                             "-i", "-", "-vf", "noise=alls=4:allf=t,vignette=PI/5,format=yuv420p",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out_path], stdin=subprocess.PIPE)
    for f in range(n):
        t = _ease(f / max(1, n - 1))
        z = z0 + (z1 - z0) * t
        camx = dx_dir * (t - 0.5) * ox * 1.6
        camy = dy_dir * (t - 0.5) * oy * 1.6
        # parallax: near pixels move more than far ones along the camera direction; zoom pushes near pixels outward
        shift = (t - 0.5) * par * W
        cx, cy = W / 2, H / 2
        mx = (xs - cx) / z + cx + ox + camx
        my = (ys - cy) / z + cy + oy + camy
        dsamp = cv2.remap(dep, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if dx_dir or dy_dir:
            mx = mx - dx_dir * shift * dsamp; my = my - dy_dir * shift * dsamp
        else:  # dolly: near layer scales faster than background
            k = 1 + (z - 1) * 0.9 * dsamp
            mx = (mx - cx - ox) / k + cx + ox; my = (my - cy - oy) / k + cy + oy
        fr = cv2.remap(img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if amb == "fire":  # flickering warm light
            fr *= 1.0 + 0.045 * np.sin(2 * np.pi * f / fps * 1.7 + seed) + 0.025 * np.sin(2 * np.pi * f / fps * 5.3)
        if fog_on:
            off = int((f * 1.2) % W)
            fog = f1[:, off:off + W][..., None] * 38.0
            fr = fr * 0.93 + fog + 6.0
        # particles
        px_ = (px + vx * f) % W; py_ = (py + vy * f + 2 * np.sin(f / fps + px)) % H
        layer = np.zeros((H, W), np.float32)
        for i in range(npart):
            cv2.circle(layer, (int(px_[i]), int(py_[i])), max(1, int(pr[i])), float(pa[i]), -1, lineType=cv2.LINE_AA)
        layer = cv2.GaussianBlur(layer, (0, 0), 1.2)[..., None]
        fr = fr * (1 - layer) + pcol * layer
        proc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode: raise RuntimeError("ffmpeg anim failed")
