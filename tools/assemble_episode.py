#!/usr/bin/env python3
"""Assemble parallel frame shards into the final 720p MP4."""
import glob, os, shutil, subprocess, wave, math, struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
OUT=os.path.join(ROOT,"output")
SHARDS=os.path.join(OUT,"shards")
FRAMES=os.path.join(OUT,"frames")
os.makedirs(FRAMES,exist_ok=True)
files=glob.glob(os.path.join(SHARDS,"**","*.jpg"),recursive=True)
files=[p for p in files if os.path.basename(p)[:-4].isdigit()]
files=sorted(files,key=lambda p:int(os.path.basename(p)[:-4]))
expected=360
if len(files)!=expected:
    raise SystemExit(f"Expected {expected} frames, found {len(files)}")
for i,p in enumerate(files):
    shutil.copyfile(p,os.path.join(FRAMES,f"{i:05d}.jpg"))
rate=44100
audio=os.path.join(OUT,"ambient.wav")
with wave.open(audio,"wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(rate)
    for n in range(rate*30):
        t=n/rate; fade=max(0,min(1,t/2,(30-t)/3))
        v=(math.sin(2*math.pi*110*t)*.035+math.sin(2*math.pi*164.81*t)*.022+math.sin(2*math.pi*220*t)*.012)*fade
        s=int(max(-1,min(1,v))*32767); w.writeframesraw(struct.pack("<hh",s,s))
video=os.path.join(OUT,"episode-01-720p.mp4")
subprocess.run(["ffmpeg","-y","-hide_banner","-loglevel","error","-framerate","12",
 "-i",os.path.join(FRAMES,"%05d.jpg"),"-i",audio,"-c:v","libx264","-preset","veryfast",
 "-crf","18","-pix_fmt","yuv420p","-r","24","-c:a","aac","-b:a","192k","-shortest",video],check=True)
print("FINAL VIDEO:",video)
