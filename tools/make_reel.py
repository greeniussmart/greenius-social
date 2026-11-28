"""Složi Instagram Reel (9:16, 1080x1920, H.264, bez zvuka) od PNG slajdova s prijelazima.
python3 tools/make_reel.py izlaz.mp4 [--sec 2.6] slajd1.png slajd2.png ...
Slajdovi: format "story" iz render.py. 4-7 slajdova = ~12-18 s. Prvi slajd = hook, zadnji = CTA."""
import subprocess, sys
args = sys.argv[1:]; out = args.pop(0); sec = 2.6
if args and args[0] == "--sec": args.pop(0); sec = float(args.pop(0))
files, fade = args, 0.5
inp = []
for f in files: inp += ["-loop", "1", "-t", str(sec + fade), "-i", f]
flt, last, off = [], "[0:v]", 0.0
for i in range(len(files)):
    flt.append(f"[{i}:v]scale=1080:1920,setsar=1,format=yuv420p,fps=30[v{i}]")
last = "[v0]"
for i in range(1, len(files)):
    off += sec
    flt.append(f"{last}[v{i}]xfade=transition=fade:duration={fade}:offset={off:.2f}[x{i}]")
    last = f"[x{i}]"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(flt), "-map", last, "-c:v", "libx264", "-preset", "veryfast",
       "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-r", "30", out]
subprocess.run(cmd, check=True, capture_output=True)
print("ok", out)
