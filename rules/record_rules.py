"""Render one short clip per rule from the study page (../index.html), frame by frame, then encode
720p H.264 with ffmpeg and export a poster still. Each clip is its own scroll plan, chosen to show one rule."""
import subprocess, pathlib, shutil, tempfile, sys
from playwright.sync_api import sync_playwright

FPS, W, H = 60, 1920, 1080
HERE = pathlib.Path(__file__).parent
STUDY = (HERE.parent / "index.html").as_uri() + "?record"
OUT = HERE / "clips"; OUT.mkdir(exist_ok=True)

def smooth(u):
    u = max(0, min(1, u)); return u*u*(3-2*u)
def _fv(u):
    r = min(1, u/0.09); r = r*r*(3-2*r); return r*(1-u)**3
_N = 2000; _C = [0.0]
for k in range(_N): _C.append(_C[-1] + _fv((k+0.5)/_N))
def flick(u):
    u = max(0, min(1, u)); return _C[int(round(u*_N))]/_C[-1]

# (start_s, end_s, from_screens, to_screens, curve) ; curve None = hold
CLIPS = {
  # the card stays pinned while the copy and the water travel past it
  "01-steel-holds":   (5.0, [(0,.4,0,0,None),(.4,2.4,0,1,smooth),(2.4,2.8,1,1,None),(2.8,4.6,1,2,smooth),(4.6,5,2,2,None)], 0),
  # scroll parked on a chapter: the water keeps drifting and reshapes, the interface sits still
  "02-water-moves":   (5.0, [(0,.3,.35,.35,None),(.3,2.6,.35,1.0,smooth),(2.6,5,1,1,None)], 6.0),
  # the row lands first, then the single accent arrives, and nowhere else
  "03-one-accent-last": (4.0, [(0,.4,1.35,1.35,None),(.4,2.6,1.35,2.0,smooth),(2.6,4,2,2,None)], 12.0),
  # scrub forward, stop halfway (the reveal stops halfway), then back: state follows the scroll, not a timer
  "04-measured-in-scroll": (6.0, [(0,.3,0,0,None),(.3,1.6,0,.5,smooth),(1.6,2.8,.5,.5,None),(2.8,3.8,.5,.15,smooth),
                                   (3.8,4.2,.15,.15,None),(4.2,5.4,.15,1,smooth),(5.4,6,1,1,None)], 18.0),
  # a slow drag, then a fast flick: every reveal lands finished and readable
  "05-thumb-outrun":  (4.5, [(0,.4,1.8,1.8,None),(.4,1.6,1.8,2.05,smooth),(1.6,2.0,2.05,2.05,None),(2.0,2.7,2.05,3,flick),(2.7,4.5,3,3,None)], 24.0),
}

def pos(plan, t):
    for a, b, f, to, c in plan:
        if a <= t < b: return to if c is None else f + (to-f)*c((t-a)/(b-a))
    return plan[-1][3]

with sync_playwright() as p:
    br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--force-color-profile=srgb"])
    for name, (dur, plan, t0) in CLIPS.items():
        if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
        fr = pathlib.Path(tempfile.mkdtemp(prefix="rf-"))
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto(STUDY); pg.wait_for_timeout(400)
        n = int(FPS*dur)
        for i in range(n):
            t = i/FPS
            pg.evaluate("([y,t,dt])=>window.__render(y,t,dt)", [pos(plan, t)*H, t0+t, 1/FPS if i else 0])
            pg.screenshot(path=str(fr/f"f{i:04d}.png"))
        pg.close()
        mp4 = OUT/f"{name}.mp4"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(FPS),"-i",str(fr/"f%04d.png"),
            "-vf","scale=1280:720:flags=lanczos","-c:v","libx264","-preset","slow","-crf","24","-pix_fmt","yuv420p",
            "-profile:v","high","-an","-movflags","+faststart",str(mp4)], check=True)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",str(fr/f"f{n-1:04d}.png"),
            "-vf","scale=1280:720:flags=lanczos","-q:v","4",str(OUT/f"{name}.jpg")], check=True)
        shutil.rmtree(fr); print("wrote", mp4, n, "frames", flush=True)
    br.close()
