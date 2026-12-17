#!/usr/bin/env python3
"""Render a 30-second anime-style animatic (720p) using Pillow and FFmpeg."""
from PIL import Image, ImageDraw, ImageFilter
import math, os, random, subprocess, wave, struct

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "output")
FRAMES = os.path.join(OUT, "frames")
W, H, FPS, DURATION = 1280, 720, 12, 30
os.makedirs(FRAMES, exist_ok=True)
random.seed(23)

def mix(a, b, t):
    return tuple(round(a[i] + (b[i]-a[i])*t) for i in range(3))

def background(t, scene):
    tops = [(8,19,49),(11,25,60),(13,30,70),(20,39,78),(17,34,68),(9,20,50)]
    bottoms = [(48,83,125),(37,73,119),(33,68,118),(65,99,137),(49,79,119),(27,52,91)]
    im = Image.new("RGB", (W,H))
    p = im.load()
    for y in range(H):
        c = mix(tops[scene], bottoms[scene], y/(H-1))
        for x in range(W): p[x,y] = c
    return im.convert("RGBA")

def glow(im, x, y, radius, color, alpha=100):
    layer = Image.new("RGBA",(W,H),(0,0,0,0))
    d = ImageDraw.Draw(layer)
    d.ellipse((x-radius,y-radius,x+radius,y+radius),fill=(*color,alpha))
    im.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius//2)))

def boy(d, x, y, s=1.0, back=False):
    # Recurring original design: midnight-teal hair, amber eyes, mustard jacket.
    def pts(values): return [(int(a*s+x),int(b*s+y)) for a,b in values]
    d.ellipse((x-48*s,y+108*s,x+48*s,y+126*s),fill=(5,13,28,110))
    d.polygon(pts([(-29,15),(29,15),(42,122),(-42,122)]),fill=(25,37,59))
    d.polygon(pts([(-43,13),(0,24),(42,13),(55,83),(-53,83)]),fill=(201,130,39))
    d.polygon(pts([(-43,13),(-5,22),(-17,78),(-53,83)]),fill=(226,160,56))
    d.polygon(pts([(-12,18),(12,18),(8,73),(-8,73)]),fill=(26,39,62))
    d.ellipse((x-29*s,y-82*s,x+29*s,y-20*s),fill=(229,170,130))
    d.ellipse((x-34*s,y-96*s,x+34*s,y-42*s),fill=(12,44,61))
    for dx,dy in [(-27,-65),(-18,-92),(-2,-100),(15,-91),(29,-76)]:
        d.polygon(pts([(dx,dy+18),(dx+7,dy-8),(dx+14,dy+17)]),fill=(17,59,76))
    if not back:
        d.ellipse((x-17*s,y-56*s,x-7*s,y-44*s),fill=(246,190,67))
        d.ellipse((x+8*s,y-56*s,x+18*s,y-44*s),fill=(246,190,67))
        d.arc((x-4*s,y-40*s,x+12*s,y-28*s),0,120,fill=(110,55,48),width=max(1,int(2*s)))

def tower(d,x,y,s=1):
    def poly(a): return [(x+u*s,y+v*s) for u,v in a]
    d.polygon(poly([(-58,145),(58,145),(34,-45),(-34,-45)]),fill=(220,218,204))
    d.polygon(poly([(-34,-45),(34,-45),(25,-94),(-25,-94)]),fill=(184,67,62))
    d.rectangle((x-24*s,y-91*s,x+24*s,y-55*s),fill=(255,220,137))
    d.polygon(poly([(-35,-94),(0,-128),(35,-94)]),fill=(37,52,75))
    for yy in (0,54,104):
        d.rectangle((x-11*s,y+yy*s,x+11*s,y+(yy+23)*s),fill=(49,73,94))

def draw(t):
    scene = min(5,int(t/5))
    u = (t%5)/5
    im = background(t,scene)
    d = ImageDraw.Draw(im,"RGBA")
    for i in range(110):
        x=(i*137+29)%W
        y=(i*71+13)%390
        r=1+i%3
        d.ellipse((x-r,y-r,x+r,y+r),fill=(220,235,255,170 if i%4 else 85))
    # slowly drifting cloud banks
    for i in range(9):
        x=(i*177+int(t*9))%(W+260)-130
        y=440+(i%3)*43
        d.ellipse((x-155,y-25,x+155,y+38),fill=(115,151,185,48))
    if scene < 3:
        for i in range(16):
            x=i*92-20; h=70+(i*43)%125
            d.rectangle((x,580-h,x+76,630),fill=(14,28,53,255))
            for wx in range(x+12,x+67,22):
                for wy in range(590-h,610,30):
                    d.rectangle((wx,wy,wx+7,wy+10),fill=(255,190,105,185))
    if scene == 0:
        boy(d,365+int(7*u),420,1.08,True)
        d.ellipse((890,128,930,168),fill=(255,225,164,230))
    elif scene == 1:
        boy(d,555,390,1.8)
        glow(im,735,480,100,(71,191,255),120)
        d=ImageDraw.Draw(im,"RGBA")
        d.ellipse((670,415,800,545),outline=(125,225,255,240),width=5)
        for k in range(12):
            a=k*math.tau/12
            x=735+58*math.cos(a); y=480+58*math.sin(a)
            d.ellipse((x-4,y-4,x+4,y+4),fill=(235,250,255,255))
    elif scene == 2:
        boy(d,330,410,1.2,True)
        path=[(500,365),(650,245),(815,300),(1010,175)]
        d.line(path,fill=(108,218,255,235),width=4)
        for x,y in path:
            glow(im,x,y,32,(75,185,255),105)
            ImageDraw.Draw(im,"RGBA").ellipse((x-7,y-7,x+7,y+7),fill=(235,250,255,255))
    elif scene == 3:
        for k in range(8):
            x=90+k*170; y=540-(k%3)*42
            d.ellipse((x-120,y-28,x+120,y+35),fill=(210,225,245,65))
        glow(im,650,310,210,(255,188,95),110)
        tower(ImageDraw.Draw(im,"RGBA"),650,365,1.35)
        boy(ImageDraw.Draw(im,"RGBA"),300,480,1.0,True)
    elif scene == 4:
        boy(d,520,390,1.7)
        glow(im,800,480,145,(255,190,78),125)
        d=ImageDraw.Draw(im,"RGBA")
        d.polygon([(700,430),(870,405),(915,545),(730,560)],fill=(255,221,143,225))
        d.line((735,465,865,450),fill=(139,91,47,210),width=4)
        d.line((745,492,850,480),fill=(139,91,47,190),width=3)
    else:
        tower(d,900,320,.82)
        boy(d,520,405,1.55,True)
        d.ellipse((155,118,200,163),fill=(255,226,164,230))
    for i in range(26):
        x=(i*83+int(t*(10+i%5)))%W
        y=(i*47+int(math.sin(t+i)*13))%H
        d.ellipse((x,y,x+3,y+3),fill=(255,220,151,155))
    # Short fade at the start/end of each five-second shot.
    fade=min(1.0,u*5,(1-u)*5)
    if fade<1:
        veil=Image.new("RGBA",(W,H),(3,8,24,int((1-fade)*255)))
        im=Image.alpha_composite(im,veil)
    return im.convert("RGB")

def soundtrack(path):
    rate=44100
    with wave.open(path,"wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(rate)
        for n in range(rate*DURATION):
            t=n/rate
            fade=max(0,min(1,t/2,(DURATION-t)/3))
            v=(math.sin(2*math.pi*110*t)*.035+
               math.sin(2*math.pi*164.81*t)*.022+
               math.sin(2*math.pi*220*t)*.012)*fade
            sample=int(max(-1,min(1,v))*32767)
            w.writeframesraw(struct.pack("<hh",sample,sample))

def main():
    os.makedirs(OUT,exist_ok=True)
    # Six storyboard panels, one representative frame from each shot.
    board=Image.new("RGB",(1280,1080),(8,15,32))
    bd=ImageDraw.Draw(board)
    for k in range(6):
        thumb=draw(k*5+2.5).resize((640,360))
        x=(k%2)*640; y=(k//2)*360
        board.paste(thumb,(x,y))
        bd.rectangle((x,y,x+639,y+359),outline=(130,180,220),width=2)
    board.save(os.path.join(OUT,"storyboard.jpg"),quality=92)
    for i in range(FPS*DURATION):
        draw(i/FPS).save(os.path.join(FRAMES,f"{i:05d}.jpg"),quality=88)
        if i%60==0: print(f"Rendered {i}/{FPS*DURATION} frames",flush=True)
    audio=os.path.join(OUT,"ambient.wav")
    soundtrack(audio)
    video=os.path.join(OUT,"episode-01-720p.mp4")
    subprocess.run(["ffmpeg","-y","-hide_banner","-loglevel","error",
        "-framerate",str(FPS),"-i",os.path.join(FRAMES,"%05d.jpg"),"-i",audio,
        "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",
        "-r","24","-c:a","aac","-b:a","128k","-shortest",video],check=True)
    print("SUCCESS:",video)

if __name__=="__main__":
    main()
