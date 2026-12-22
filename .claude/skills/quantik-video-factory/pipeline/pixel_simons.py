"""Render QuanTik's Simons–Buffett draft art. Run python pipeline/pixel_simons.py."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi,exp
from functools import lru_cache
from fontTools.ttLib import TTFont

import json, random, tempfile, subprocess, sys, runpy, os, contextlib, io

root=Path(__file__).resolve().parents[1]
ep=root/'episodes/simons-buffett-longform'
out=root.parents[2]/'social-output'/ep.name/'art'
out.mkdir(parents=True,exist_ok=True)
assets=root/'brand/assets'
sheet_src=Image.open(root/'episodes/02-testable-hypothesis/host-pixel-sprites.png')
q=json.loads((ep/'examples_out.json').read_text())
with tempfile.TemporaryDirectory() as tmp,contextlib.chdir(tmp),contextlib.redirect_stdout(io.StringIO()):
    a=runpy.run_path(str(ep/'examples.py'))
    assert a['out']==q and q['geo_mean']==0, 'Sai dữ liệu'
B,D,E,W,M,O,G,R,Y,K,S,L,U='#080d0b #0d1913 #294337 #edf4ef #a6b9ad #ff914d #67d6a5 #f08088 #e3c16c #142e25 #875335 #d8a37b #42725b'.split()
fonts=[assets/'fonts'/p for p in ['BeVietnamPro-Bold.ttf','IBMPlexMono-Bold.ttf']]+[Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')]
maps=[TTFont(p).getBestCmap() for p in fonts]
@lru_cache(None)
def font(i,n):return ImageFont.truetype(str(fonts[i]),n)
def box(x,y,w,h,c,b=None):
    draw.rectangle((x,y,x+w-1,y+h-1),c,b)
def line(p,c,w=1):draw.line(p,c,w)
def oval(x,y,r,c,b=None):draw.ellipse((x-r,y-r,x+r,y+r),c,b)
def poly(p,c):draw.polygon(p,c)
def txt(x,y,s,n=14,c=W,m=False,width=None):
    texts.append((x,y,str(s),n,c,m,width or (min(x,Wd-x)-9)*2))
def overlay(im):
    # Ảnh thật và logo dán ở độ phân giải đầy đủ sau khi phóng ×4, để không bị vỡ hạt.
    for name,x,y,w,h in hires:
        src=logo_src if name=='LOGO' else Image.open(ep/'assets/real'/name).convert('RGB')
        im.paste(src.resize((w*4,h*4),Image.Resampling.LANCZOS),(x*4,y*4))
    hires.clear()
    pen=ImageDraw.Draw(im)
    for x,y,s,n,c,m,width in texts:
        runs=[]
        for ch in s:
            i=next(i for i in ([1,0,2] if m or ch.isdigit() else [0,1,2]) if ord(ch) in maps[i])
            if runs and runs[-1][0]==i:runs[-1][1]+=ch
            else:runs.append([i,ch])
        size=n*4
        while True:
            parts=[(font(i,size),z) for i,z in runs]
            w=sum(f.getlength(z) for f,z in parts)
            if w<=width*4:break
            size-=1
        left=x*4-w/2
        for f,z in parts:
            pen.text((left,y*4+size*.34),z,font=f,anchor='ls',fill=c)
            left+=f.getlength(z)
def panel(x,y,w,h,col=E):
    box(x+3,y+4,w,h,ink);box(x,y,w,h,ink,cream);box(x+1,y+1,w-2,2,teal)
    box(x+2,y+3,2,h-6,navy);box(x+3,y+h-4,w-6,2,B)
    for i in (x+4,x+w-6):
        for j in (y+5,y+h-6):box(i,j,2,2,col)
def frame(x,y,w,h):
    box(x-6,y-6,w+12,h+12,S,B);box(x-4,y-4,w+8,h+8,K,Y);box(x-2,y-2,w+4,h+4,B)
def photo(name,x,y,w):
    p=Image.open(ep/'assets/real'/name).convert('RGB')
    h=round(w*p.height/p.width);frame(x,y,w,h)
    box(x,y,w,h,B);hires.append((name,x,y,w,h));sources.add(name)
def lock(x,y,c):
    oval(x,y-7,14,K,c);oval(x,y-7,10,B,c);box(x-12,y-9,25,11,K)
    box(x-18,y-1,37,29,c,B);box(x-15,y+2,31,2,W);box(x-15,y+23,31,3,S)
    oval(x,y+10,4,B);box(x-2,y+10,5,9,B)
def man(x,y,t=0,col=G,old=False):
    for j in [-1,1]:
        u=x+j*(4+t);line([(x+j*4,y-16),(u,y-3),(u+3,y-3)],B,6)
        box(u-2,y-4,8,3,M)
    box(x-9,y-34,19,20,col,B);box(x-8,y-33,4,18,navy);box(x-3,y-33,6,3,W);box(x-6,y-33,3,17,K);box(x+6,y-29,6,11,L,B)
    draw.ellipse((x-14,y-2,x+14,y+1),ink);box(x-9,y-49,19,17,L,B);box(x-10,y-52,19,7,W if old else B)
    box(x-10,y-48,5,11,M if old else B);box(x-8,y-51,13,2,stone);box(x-6,y-44,3,6,O);box(x+4,y-43,2,3,B)
    if old:box(x-3,y-37,12,6,W)
def tree(x,y,h):
    box(x-4,y-h,8,h,S)
    for i in range(3):
        v=y-h-12+i*13;r=16+i*5
        poly([(x,v-15),(x-r,v+16),(x+r,v+16)],U if i==0 else E)
        poly([(x,v-15),(x,v+16),(x+r,v+16)],K)
def board(x,y,w,h):
    frame(x,y,w,h);box(x,y,w,h,E)
    for i,s in enumerate(['Σ  x + y    α','P(x)   λ · t','a² + b² = c²','E(X)   σ   β']):
        if code!='S01b' or i<2:
            txt(x+w/2,y+17+i*(h-30)/4,s,13,M if code=='S01b' else U,True,w-8)
# Composite the unmodified idle cell once at delivery resolution.
idle=sheet_src.convert('RGBA').crop((0,0,sheet_src.width//2,sheet_src.height//2))
idle=idle.crop(idle.getchannel('A').point(lambda a: 255 if a>150 else 0).getbbox())
def person(x,y,t):
    global sprite
    h=idle.height if Wd==480 else 432
    pose=idle if h==idle.height else idle.resize((round(idle.width*h/idle.height),h),Image.Resampling.NEAREST)
    draw.ellipse((x-28,y-3,x+26,y+3),ink)
    sprite=(pose,(4*x-pose.width//2,4*y-h))

def arrow(x,y,c=G):
    box(x-20,y-2,32,5,c);poly([(x+9,y-10),(x+21,y),(x+9,y+10)],c)
def coin(x,y):
    oval(x,y,8,O,B);oval(x,y-1,6,Y,S);box(x-1,y-5,3,9,S)
def chest(x,y):
    box(x-42,y-25,85,52,S,Y);box(x-39,y-22,79,46,B)
    for i in [-34,29]:box(x+i,y-26,6,54,Y)
    txt(x,y,'FLOAT',14,Y,True,55)
def fmt(v,k=2):return f'{v:.{k}f}'.replace('.',',').replace('-','−')
def title(s):
    w=min(430,len(s)*11+26)
    box(C-w//2,44,w,30,ink);box(C-w//2,44,4,30,O)
    txt(C,59,s,16,W,False,w-12)
def rows(items,t=3):
    for i,(s,c) in enumerate(items[:t]):
        y=87+i*48;panel(54,y,372,40);box(54,y,4,40,c);txt(C,y+19,s,16,c,True,350)
def layers(name):
    global canvas,draw,texts
    p=canvas.resize((Wd*4,H*4),Image.Resampling.NEAREST);overlay(p)
    p.save(out/f'{code}_{name}.png')
    pieces.append(p);canvas=Image.new('RGBA',(Wd,H));draw=ImageDraw.Draw(canvas);texts=[]
# Daylight tiles: Lower Manhattan, East River, the park and the exchange.
ink='#18344b'
sea='#52afd0'
sky='#90d8ec'
cream='#ffe6b5'
stone='#ad8974'
brick='#bc6549'
navy='#285676'
teal='#387f95'
sun='#ffcf72'
def cloud(x,y,k):
    for i,r in enumerate([3,6,9,5,4]):
        oval(x+i*6*k,y-r*k//2,r*k,W)
    box(x-4*k,y,34*k,5*k,sky)
    for dx in [-9,8,21]:box(x+dx*k,y+3*k,10*k,k,W)

def tower(x,y,w,depth,kind,rng):
    face,side,glass,lit=[(M,sea,W,sky),(cream,stone,teal,Y),(teal,navy,sky,W),(brick,S,L,cream)][kind]
    h=H-y
    box(x,y,w,h,face);box(x+w*2//3,y,w//3+1,h,side)
    box(x,y,w,2,lit)
    box(x+3,y-5,w//2,5,side);box(x+4,y-5,w//2,1,face)
    # Rooftop water tanks on the taller brick buildings.
    if w>=27 and kind in (1,3) and y>70:
        for dx in (6,15):box(x+dx,y-11,2,10,ink)
        box(x+4,y-20,15,13,S,ink)
        for dx in (6,8,10,12):box(x+dx,y-19,1,10,L)
        for v in (y-17,y-11):box(x+4,v,15,1,ink)
        poly([(x+2,y-20),(x+11,y-26),(x+20,y-20)],navy)
    if depth and rng.randrange(3)==0:
        box(x+w//2,y-19,1,17,ink);box(x+w//2,y-20,2,2,R)
    for j in range(y+5,min(H,y+depth),7):
        for u in range(x+3,x+w-2,5):
            box(u,j,3,4,rng.choice([glass,glass,lit]) if u<x+w*2//3 else navy)
            box(u,j,3,1,side)
            if u<x+w*2//3 and kind:
                box(u,j+1,1,2,W);box(u,j+4,4,1,side)
        if kind==1:box(x,j+5,w,1,W)
    if w>50:
        for v in range(y+19,y+depth-12,21):
            box(x+17,v,28,2,ink)
            for u in range(x+17,x+46,4):box(u,v-5,1,6,ink)
            box(x+17,v-6,28,1,ink)
            line([(x+20,v),(x+40,v+19)],ink,2)
            line([(x+23,v),(x+43,v+19)],cream)

def skyline(rng,h):
    box(0,0,Wd,H,sky)
    oval(Wd-99,88,32,cream);oval(Wd-99,88,27,W)
    for i in range(8):cloud(rng.randint(-30,Wd),rng.randint(33,105),rng.choice([1,2]))
    for i in range(6):
        x=rng.randrange(25,Wd-10);y=rng.randint(43,104)
        line([(x-4,y),(x,y+2),(x+3,y-1)],navy)
    for dep in range(2):
        x=-9
        while x<Wd:
            w=rng.randint(16,36)
            tower(x,h-rng.randint(32,90) + dep*23,w,102,0 if not dep else rng.choice([1,2,3]),rng)
            x+=w+2
    x=Wd-67
    for i,w in enumerate([42,32,22,13,6]):
        y=h-66-i*16
        box(x-w//2,y,w,66 if not i else 17,cream)
        box(x,y,w//2,66 if not i else 17,stone)
        for u in range(x-w//2+2,x+w//2,4):box(u,y+3,2,57 if not i else 12,navy)
        box(x-w//2,y,w,2,W)
    box(x,h-151,2,21,ink)
    box(0,h,Wd,H-h,sea)
    for _ in range(280):
        box(rng.randrange(Wd),rng.randrange(h,H),rng.randrange(2,23),1,rng.choice([sky,W,teal]))
    for x in [38,Wd-140]:
        box(x,h+14,38,4,ink);box(x+6,h+7,24,7,W);box(x+10,h+3,12,4,O)
        for i in range(5):box(x+9+i*4,h+9,2,2,navy)

def flag(x,y):
    line([(x,y+30),(x+32,y-5)],ink,2);oval(x+32,y-5,2,Y)
    for j in range(13):
        for u in range(39):
            box(x+32-u,y-3+j*2+u//6+round(2*sin(u/6)),1,2,brick if j%2==0 else W)
    box(x+15,y-3,18,14,navy)
    for i in range(4):
        for j in range(3):box(x+17+i*4,y+j*4,1,1,W)

def exchange(x,w):
    box(x,83,w,118,stone)
    poly([(x-6,86),(x+w//2,45),(x+w+6,86)],ink)
    poly([(x-5,84),(x+w//2,46),(x+w+5,84)],cream)
    poly([(x+8,80),(x+w//2,55),(x+w-8,80)],stone)
    for i in range(7):
        u=x+w//2+(i-3)*8;v=61+abs(i-3)*4
        oval(u,v,2,cream);box(u-2,v+3,5,79-v,cream)
    box(x-4,86,w+8,12,cream)
    for j in range(x, x+w,4):box(j,86,2,3,S)
    box(x,95,w,2,S)
    for i in range(5):
        u=x+17+i*((w-18)//5)
        box(u,104,13,78,S)
        for v in range(111,181,17):
            box(u+1,v,10,15,ink)
            box(u+2,v+1,4,12,teal);box(u+7,v+1,3,12,navy)
            box(u+2,v+3,8,1,cream)
            box(u+1,v+14,11,1,L)
    for i in range(6):
        u=x+5+i*((w-18)//5)
        box(u,99,11,88,cream);box(u+8,98,4,90,L)
        for j in (2,5):
            box(u+j,105,1,72,W);box(u+j+1,105,1,72,L)
        for z in (u,u+10):oval(z,102,3,S);oval(z,101,2,cream)
        for v in [98,102,179,184]:box(u-2,v,16,3,W)
    for i in range(3):box(x-i*3,188+i*4,w+i*6,3,cream)
    flag(x+5,106);flag(x+w-45,106)

def taxi(x,y):
    draw.ellipse((x-3,y-2,x+72,y+6),ink)
    box(x+3,y-9,65,11,O,ink);box(x,y-6,71,6,Y,ink)
    poly([(x+9,y-10),(x+20,y-21),(x+46,y-21),(x+56,y-10)],Y)
    for i in range(2):box(x+20+i*15,y-19,13,8,navy,W)
    box(x+26,y-25,13,4,W,ink);box(x+61,y-7,7,3,W)
    for i in range(10):box(x+25+i*2,y-7+i%2*2,2,2,B)
    for i in (14,54):
        oval(x+i,y,6,B);oval(x+i,y,4,stone);oval(x+i,y,3,W);oval(x+i,y,2,ink)
    for i in (21,36):
        line([(x+i,y-12),(x+i+6,y-18)],sky,2)
        box(x+i,y-9,4,1,ink)
    box(x+2,y-6,4,3,R);box(x+68,y-2,4,2,W)

def foliage(x,y,r,rng):
    for j in range(36):
        u=x+rng.randint(-r,r);v=y+rng.randint(-r//2,r//2)
        oval(u,v,7,U);oval(u-1,v-3,6,G if j%3 else Y)
        box(u-3,v-7,4,2,cream)
        for dx,dy in [(-6,-4),(-2,-8),(1,-6),(4,-3)]:
            box(u+dx,v+dy,2,1,W);box(u+dx+1,v+dy+4,2,1,U)
def park(rng):
    box(0,142,Wd,80,U);box(0,163,Wd,57,G)
    for i in range(17):foliage(i*32,150,13,rng)
    for x in (8,228,461):
        box(x,89,11,103,S);box(x,105,3,80,L)
        for i in [-1,1]:line([(x+4,128),(x+33*i,88)],S,5)
        foliage(x,83,40,rng)
    box(0,188,480,24,cream)
    for i in range(240):box(rng.randrange(480),rng.randrange(189,211),rng.randrange(1,7),1,L)
    for x in [27,382]:
        for j in range(4):box(x,163+j*5,40,4,S);box(x,163+j*5,40,1,O)
        for u in [x+4,x+34]:box(u,182,3,9,ink)
    for i in range(27):oval(rng.randrange(480),rng.randrange(201,211),2,rng.choice([Y,W,R]))

def office(rng):
    for x in range(0,480,80):
        box(x,31,6,150,ink);box(x+1,31,2,150,cream)
        for j in range(5):line([(x+10+j*3,115),(x+40+j*3,46)],W)
    box(0,85,480,5,navy);box(0,169,480,38,S)
    for i in range(12):box(i*40+2,174,36,28,brick,L)
    for i in range(8):box(0,33+i*3,480,2,stone)
    box(0,199,480,36,S);box(0,200,480,4,Y)
    for _ in range(80):box(rng.randrange(480),rng.randrange(205,236),rng.randrange(5,32),1,stone)
    for x in [23,448]:
        for j in range(11):
            u=x+rng.randrange(-22,23);v=rng.randrange(120,180)
            line([(x,186),(u,v)],U,2);oval(u,v,5,U);oval(u-2,v-3,3,G)
        box(x-11,177,23,25,brick,ink);box(x-13,174,27,6,L,S)

def bridge(rng):
    for x in [56,409]:
        for i in (-1,1):
            for k in range(0,181,6):
                y=int(88+75*(1-(1-k/180)**2))
                box(x+i*k,y,1,177-y,navy)
                line([(x+i*k,y),(x+i*(k+6),int(88+75*(1-(1-(k+6)/180)**2)))],ink,2)
        for u in (x-18,x+9):
            box(u,80,11,130,stone,ink);box(u+1,82,4,127,cream)
            for y in range(84,209,7):box(u+1,y,9,1,S)
        box(x-19,79,40,9,cream,S);box(x-20,96,42,8,L,S)
        box(x-1,56,2,23,ink);box(x,56,17,9,brick);box(x,59,17,2,W)
    box(0,177,Wd,10,ink)
    for x in range(0,Wd,12):
        line([(x,177),(x+6,185),(x+12,177)],cream)
        box(x,178,1,9,stone)

def regional_view(rng, woodland=False):
    box(0,0,Wd,H,sky)
    for x,y in [(8,74),(148,97),(315,76),(408,64)]:
        cloud(x,y,2)
    for x in range(-10,500,16):
        oval(x,137+rng.randrange(-7,8),21,U)
    if woodland:
        box(0,132,480,80,U)
        for x in range(0,500,34):
            tree(x,185,rng.randint(47,80))
            foliage(x,129,15,rng)
        box(0,183,480,18,G)
        for x in range(0,480,5):
            box(x,rng.randint(186,200),3,1,Y)
        return
    # Low brick commercial blocks and pitched roofs of the Midwest.
    box(0,134,480,60,G)
    for x in range(-12,480,54):
        y=rng.randint(102,123)
        box(x,y,51,50,rng.choice([brick,stone,L]),S)
        box(x,y,51,3,cream)
        for j in range(y+6,149,10):
            for u in range(x+4,x+47,9):
                box(u,j,6,8,navy,cream);box(u+1,j+1,2,4,sea)
    for x in range(-15,480,70):
        box(x,147,48,26,cream,S)
        poly([(x-4,148),(x+21,129),(x+52,148)],S)
        line([(x-4,147),(x+21,128),(x+52,147)],L,2)
        box(x+20,151,9,20,brick)
        for u in [x+6,x+34]:box(u,152,8,9,teal,W)
        foliage(x+57,152,7,rng)

def street_foreground():
    # Reserve the lower Shorts controls area for decorative scenery only.
    box(0,375,270,105,navy)
    for x in range(-12,270,44):
        box(x,375,42,15,stone);box(x,376,42,3,cream)
        box(x,423,25,2,Y)
    for x in range(12,140,18):box(x,396,9,18,W)
    taxi(167,414)
    box(0,436,270,44,stone)
    for y in (436,451,466):
        for x in range(-y%24-40,270,42):
            box(x,y,41,14,L);box(x,y,41,2,cream)
    for x in (14,255):
        box(x-5,405,10,60,S)
        for y in (406,423,446):foliage(x,y,14,random.Random(x+y))

def backdrop(s):
    rng=random.Random(s)
    if s in ('S25','S25b','S31','S04'):
        regional_view(rng,woodland=s=='S04')
    else:
        skyline(rng,198 if H==270 else 350)
    if H>270:street_foreground()
    if s in ('S16','S19','S28'):park(rng)
    elif s in ('S25','S25b','S31','S01b'):office(rng)
    elif s=='S13':bridge(rng)
    elif s in ('S01','TH1','S07','S08','S27','S03','S06','S20','S22','S02','S10','S23','S18','S09','S21') and H==270:
        exchange(-26,147)
        tower(401,39,82,160,1,rng);flag(420,78)
        box(0,200,480,35,navy)
        for i in range(15):box(i*36,222,18,2,cream)
        taxi(394,218)
        if s in ('S07','S20','S22'):
            box(21,105,4,95,ink);box(6,105,63,14,U,W);txt(37,112,'WALL ST',8,W,False,58)
    elif s=='S05':
        box(0,36,480,200,navy)
        for i in range(20):box(i*25,37,4,149,teal)
        for x in (36,444):
            for j in range(6):oval(x,60+j*24,6,Y,W)
    elif s=='S30':
        for i in range(110):
            u=rng.randint(0,480);v=rng.randint(38,202);line([(u,v),(u-5,v+12)],W)
    elif s=='S26':
        box(0,186,480,48,navy)
        for x in range(0,480,36):box(x,198,20,3,W)
    if s in ('S11','S14','S17','S12','S21','S23','S18','S09','S15','S03b'):
        panel(14,42,452,191,cream);box(18,46,444,183,navy)
        for i in range(24,461,12):box(i,48,1,178,ink)
        for i in range(48,228,12):box(20,i,441,1,ink)
    if s in ('S13','S16','S19','S26','S30','S29','S24','S07','S04','S08'):
        box(0,201,480,35,ink)
    if s=='S24':
        for x in (26,389):
            for i in range(3):
                box(x,87+i*35,65,26,ink,cream)
                for k in range(15):box(x+3+k*4,103+i*35-k%7,3,6+k%7,G if k%3 else O)
    box(0,0,Wd,76 if H>270 else 36,ink)
    box(0,74 if H>270 else 34,Wd,2,O)
    box(0,358 if H>270 else 235,Wd,19 if H>270 else 35,ink)
    box(0,358 if H>270 else 235,Wd,1,Y)

def exchange_desk():
    box(0,36,480,199,ink)
    for x in range(0,480,24):box(x,36,1,199,navy)
    for y in range(36,235,16):box(0,y,480,1,navy)
    for x in (6,470):
        for y in range(45,230,16):box(x,y,3,7,teal)

def capsule(x,y,w,z,c=W,sz=12):
    box(x-w//2,y-10,w,22,ink)
    txt(x,y,z,sz,c,False,w-6)

def market(t):
    b,h=a['bid_q'],a['ask_q']
    if t<5:
        x=106+33*t
        r=21+12*t*t
        box(x-3,42,6,181,G)
        box(x-r,max(36,110-t*19),2*r,min(196,63+t*33),G,ink)
        box(x-r+3,max(38,113-t*19),4,58+t*31,W)
        if t<3:box(352+t*46,110,43,64,G,ink)
        return
    for x,w,accent in [(12,295,G),(346,123,R)]:
        box(x,67,w,133,S,ink)
        box(x+6,80,w-12,117,ink)
        for u in range(x+9,x+w-17,14):
            box(u,105,10,27,navy);box(u+1,105,2,26,teal)
            box(u,116,10,1,cream)
        for u in range(x,x+w-12,13):
            c=accent if (u-x)//13%2==0 else cream
            box(u,78,13,19,c);box(u,95,13,3,L)
            draw.pieslice((u,91,u+12,103),0,180,c)
        for u in (x,x+w-6):
            box(u,99,6,103,stone,ink);box(u+1,102,2,95,cream)
        box(x,49,w,28,ink,cream)
    txt(159,62,'MUA   '+fmt(a['bid_px']),17,G)
    txt(407,62,'BÁN  '+fmt(a['ask_px']),15,R)
    for i in range(b//h+1):
        x=407 if i==b//h else 35+i*31
        c=R if i==b//h else [G,sky,Y][i%3]
        man(x,198,0,c)
        box(x-9,147,17,5,[S,ink,brick][i%3])
        box(x-11,170,23,15,cream,ink)
        box(x-8,173,13,1,S);box(x-8,176,8,1,S);oval(x+6,179,2,brick)
        for dx in (-10,9):box(x+dx,176,4,6,L,ink)
    for x,w,c in [(18,275,G),(388,38,R)]:
        line([(x,137),(x,133),(x+w,133),(x+w,137)],c,2)
    box(24,106,263,24,ink);box(356,106,102,24,ink)
    txt(156,118,f'{b//h} × {h} = {b}',13,G,True)
    txt(407,118,f'{h}',13,R,True)
    txt(C,217,f'Mỗi phiếu đại diện cho {h} cổ phiếu',12)
    for i in range(22):
        u=i*23;v=48+(i*17)%161;r=(11-t)*2
        if r and i%6>=t-6:box(u,v,r,r,G,U)

def ledger(t):
    exchange_desk()
    b,h=a['bid_q'],a['ask_q']
    txt(C,56,'Sổ lệnh minh họa',16)
    for x,c,z,p,n in [(124,G,'Mua',a['bid_px'],b),(356,R,'Bán',a['ask_px'],h)]:
        panel(x-105,74,210,43)
        txt(x,95,f'{z}  {fmt(p)} × {n}',15,c,True,194)
    for i in range((b+h)//h):
        x=20+i*44;c=G if i<b//h else R
        box(x,127,41,19,c);box(x+2,129,37,2,W)
    if t>=1:txt(C,170,f'I = ({b} − {h}) / ({b} + {h})',16,W,True)
    if t>=2:
        txt(C,208,f'I = {fmt(q["qi"],1)}',23,G,True)

def logistic():
    exchange_desk()
    txt(C,55,'Giá giữa có tăng ở lần đổi kế tiếp?',16)
    line([(49,81),(49,191),(239,191)],W,2)
    for y in [89,138]:
        for x in range(50,237,7):box(x,y,3,1,M)
    line([(x,round(190-101/(1+exp(-(x-144)/18)))) for x in range(50,236)],G,3)
    for x,z in [(51,'−1'),(144,'0'),(234,'1')]:txt(x,201,z,10)
    txt(31,86,'P  1',10);txt(32,190,'0',10);txt(252,190,'I',11)
    panel(260,84,205,98)
    txt(362,105,'P = 1 / (1 + e⁻⁽ᵃ⁺ᵇᴵ⁾)',14,Y,True,192)
    txt(362,137,'a, b ước lượng từ dữ liệu',12,W,False,193)
    txt(362,161,'Đường cong minh họa',10,M)
    txt(C,222,'Gould & Bonart  ·  arXiv 1512.03492',10,M)

def convergence(t):
    exchange_desk()
    txt(C,54,'Hai cổ phiếu cùng tăng',16)
    for x,z in [(97,'Vị thế'),(214,'Mở'),(330,'Đóng'),(422,'Lãi / lỗ')]:
        txt(x,81,z,11,M)
    for i,(label,k,c) in enumerate([('Bán khống A','a',R),('Mua B','b',G)]):

        y=108+i*39
        u,v=a[k+'0'],a[k+'1']
        pnl=q['pnl_short_a' if not i else 'pnl_long_b']
        box(18,y-16,444,33,navy);box(18,y-16,4,33,c)
        txt(95,y,label,13)
        txt(214,y,fmt(u,0),15,W,True);txt(330,y,fmt(v,0),15,W,True)
        line([(244,y+6),(292,y-6)],G,2);poly([(293,y-7),(284,y-8),(287,y)],G)
        if t>=1:txt(422,y,('+' if pnl>0 else '')+fmt(pnl,0),17,c,True)
    if t==2:
        txt(95,182,'Chênh lệch',12,Y)
        for x,z in [(214,'spread_open'),(330,'spread_close')]:txt(x,182,fmt(q[z],0),14,Y)
        arrow(270,182,Y)
        txt(C,214,f"Tổng +{q['pnl_pair']:g}  (trước chi phí)",16,G)

def console(t):
    box(0,36,480,199,navy)
    for x in range(0,480,40):box(x,36,2,195,ink)
    for x in (15,310):
        box(x,40,145,4,cream);box(x,44,145,2,sky)
    for i in range(3):
        for j in range(2):
            x=302+84*j;y=53+i*46
            panel(x,y,80,41)
            for k in range(14):
                h=round(12+8*sin(k*.54+i*3+j+t*.22))
                box(x+6+k*5,y+31-h,3,h,G if j else O)
    box(290,191,190,38,ink)
    for i in range(30):box(297+i*6,197,3,4,Y if i%3 else R)
    panel(19,53,265,172)
    for i in range(3):
        x=65+86*i
        path=[(x,103),(x,130),(151,154)]
        line(path,B,7);line(path,G,3)
        for r,c in [(24,B),(21,teal),(17,G if t!=i+1 else U)]:oval(x,89,r,c)
        box(x-8,77,10,2,W)
        txt(x,90,i+1,15,ink)
    panel(117,147,68,43)
    box(134,152,34,30,B);line([(150,177),(160,157)],O,7);box(147,155,23,6,Y)
    txt(151,204,'Thị trường chung',14,Y)
    person(383,228,t)

def scene(s,t):
    v=Wd==270
    if s in ('S01','TH1','S01b'):
        if s=='S01b':
            box(0,36,480,199,navy)
            for x in (17,374):
                box(x,51,90,145,ink,cream)
                for i in range(7):tree(x+10+i*11,192,65+(i*23)%54)
                box(x+3,140,84,48,ink,stone)
                for i in range(7):
                    for j in range(3):box(x+7+i*11,146+j*12,7,7,Y if (i+j)%3 else teal)
                box(x+41,51,4,144,S);box(x,120,90,4,S)
            box(0,198,480,37,S)
            for y in range(200,235,7):box(0,y,480,1,stone)
        if v:board(20,107,230,218)
        elif s=='S01b':board(93,64,294,137)
        elif s=='S01':board(243,81,203,104)
        if s=='S01b':
            # Anonymous lecturer, back view. Shoulder, elbow and chalk tip.
            box(102,193,273,4,L);box(110,189,25,5,S);box(139,191,10,2,W)
            draw.ellipse((158,219,244,230),ink)
            for x in (184,204):
                box(x,198,16,25,ink,B);box(x+1,219,20,6,B)
            poly([(173,161),(192,151),(212,151),(229,162),(226,207),(171,207)],B)
            poly([(175,162),(192,153),(208,153),(226,162),(223,204),(173,204)],navy)
            line([(174,166),(171,192),(179,200)],ink,10)
            for x in (180,192,216):line([(x,166),(x+2,199)],teal)
            box(194,144,16,13,L);poly([(184,153),(211,153),(207,162),(190,158)],W)
            oval(201,133,19,ink);oval(201,133,17,L)
            for x,y,r in [(190,127,10),(201,120,10),(213,123,8),(188,137,7),(197,138,9),(207,137,8)]:
                oval(x,y,r,M);oval(x-1,y-3,r-2,W)
            box(215,131,6,2,ink);box(219,137,4,11,W)
            hand=(242+t*3,132+t%3*4)
            line([(221,165),(239,177),hand],ink,12)
            line([(221,163),(238,174),hand],navy,8)
            line([(221,160),(236,170)],teal,2)
            oval(*hand,5,L,S)
            line([(hand[0],hand[1]),(hand[0]+5,hand[1]-7)],W,2)
            line([(247+i*3,125+i%3*4) for i in range(t+1)],W,2)
            capsule(323,187,85,'Minh họa',Y);return
        if s=='S01':
            if not v:
                box(8,47,99,20,ink);box(9,48,96,17,U,W)
                txt(57,56,'WALL ST',12,W,True)
                for i in range(7):
                    box(128+i*27,213,16,14,cream)
            layers('bg')
        photo('simons.jpg',35 if v else 40,130 if v else 76,180)
        if s=='TH1':
            box(232,54,222,151,ink);lock(344,85,Y);txt(344,151,'66%/năm?',34,O,False,209);txt(344,190,'Medallion · trước phí',13);return
        layers('mid')
        x,y=(125,266) if v else (346,113)
        box(x-100,y-23,201,44,B);txt(x,y,'JIM SIMONS',26,O,True,194)
        panel(x-92,y+30,184,42);txt(x,y+44,'MEDALLION FUND',14,Y,True);txt(x,y+61,'Minh họa',8,M)
    elif s=='S02':
        title('Medallion   /   1988–2018')
        for i,(p,z) in enumerate([('~66%','trước phí'),('~39%','sau phí')][:t+1]):
            x=132+216*i;panel(x-98,83,196,117);txt(x,128,p,41,[O,G][i],True);txt(x,176,'/năm  '+z,14)
        box(0,209,480,26,ink);txt(C,222,'Trung bình theo từng năm, không phải lãi kép · Zuckerman (2019)',10,M)
    elif s=='S03':
        title('Renaissance Technologies');panel(47,84,386,132,U);panel(59,94,157,111)
        for x,y,r,j in [(105,137,31,1),(166,166,24,-1)]:
            oval(x,y,r,E,M)
            for i in range(8):
                u=(i+t*j/6)*pi/4
                line([(x+cos(u)*8,y+sin(u)*8),(x+cos(u)*(r+5),y+sin(u)*(r+5))],U,9)
            oval(x,y,11,B,Y);oval(x,y,4,O)
        for i in range(3):lock(261+i*56,139,U);txt(261+i*56,185,i+1,12,M)
    elif s=='S03b':
        title('Trung bình cộng và lãi kép')
        line([(49,163),(430,163)],M,2)
        for i,z in enumerate(a['r']):
            h=round(z*64);x=116+i*220;box(x-39,min(163,163-h),78,abs(h),[G,R][i])
            txt(x,84 if not i else 204,('+' if z>0 else '')+fmt(z*100,0)+'%',13)
        line([(56,163),(230,95),(414,163)],Y,3)
        for x,y in [(56,163),(230,95),(414,163)]:oval(x,y,5,Y,B)
        txt(C,221,f"Trung bình cộng {q['arith_mean']:.0%} · tài sản cuối = ban đầu",13)
    elif s=='S04':
        title('Từ toán học đến Medallion');
        for i,label in enumerate(['IDA','Stony Brook','Long Island']):
            x=70+i*110-t*2
            if i==2:tree(x+40,201,82);tree(x-37,200,65)
            box(x-40,131,81,66,E,M)
            if i==1:poly([(x-48,132),(x,104),(x+48,132)],Y)
            for j in range(4):
                box(x-34+j*19,141,11,46 if i==1 else 18,M if i==1 else G,B)
                if i==0:box(x-34+j*19,166,11,19,K,Y)
            box(x-46,80,92,22,ink);txt(x,91,label,11,W,False,102)
        photo('simons.jpg',344,113,108)
        txt(C,219,'1982   Renaissance Technologies     /     1988   Medallion',12,Y)
    elif s=='S05':
        title('TED 2015');draw.ellipse((54,166,426,232),S,O)
        for x in [168,312]:
            poly([(x-9,79),(x+9,79),(x+64,188),(x-64,188)],E)
            box(x-29,145,60,53,S,Y);oval(x,127,15,B);box(x-18,143,37,40,B);box(x-24,169,49,17,K)
        txt(C,220,'Minh họa',10)
    elif s=='S06':
        for i,z in enumerate(['Bên trong một cây nến','Dấu chân lệnh lớn','Hai cổ phiếu, một sợi dây']):
            y=(117+i*79) if v else 75+i*54;c=Y if i<=t else E
            panel(19,y-25,Wd-(56 if v else 38),73 if v else 50,c)
            lock(49,y+8 if v else y-3,c);txt(85,y,i+1,13,c)
            if v:
                words=z.split();txt(160,y-4,' '.join(words[:3]),14,W,False,132);txt(160,y+16,' '.join(words[3:]),14,W,False,132)
            else:txt(268,y,z,16,W,False,325)
        if v:box(0,327,270,33,ink);txt(125,337,'Giả thuyết minh họa,',10,M);txt(125,350,'không phải mô hình của Medallion',10,M)
        else:box(0,211,480,24,ink);txt(C,223,'Giả thuyết minh họa, không phải mô hình của Medallion',11,M)
    elif s=='S07':
        title('Hai cây nến giống hệt nhau?');
        for x in (106,374):box(x-2,90,5,109,G);box(x-21,110,43,64,G,ink);box(x+12,111,9,62,U);box(x-18,112,3,60,W)
        person(239,226,t);oval(279,92-t%3,13,ink);txt(279,92-t%3,'?',18,Y)
    elif s=='S08':market(t)
    elif s=='S09':ledger(t)
    elif s=='S10':
        panel(49,67,382,135);txt(C,108,f"“{q['qi']:.0%} sẽ tăng”",26);line([(116,123),(362,92)],R,6)
        txt(C,168,'I ∈ [−1, 1] là chỉ số, chưa phải xác suất',14,Y)
    elif s=='S11':logistic()
    elif s=='S12':
        for i,z in enumerate(['Ước lượng','Kiểm tra ngoài mẫu']):
            x=130+i*220;box(x-109,51,218,32,[E,K][i]);txt(x,66,z)
        for i in range(5):
            if i!=2 or t<3:man(61+i*34,175,0,G if i!=2 else [Y,E,K][t])
        txt(C,224,f"Giá giữa = ({fmt(a['bid_px'])} + {fmt(a['ask_px'])}) / 2 = {fmt(q['mid'],3)}",11,Y,True)
        arrow(338,150);txt(337,119,fmt(q['mid'],3)+' → '+fmt(a['ask_px']),14,Y,True)
        txt(128,196,'Lệnh hủy');txt(337,196,'Giá giữa khó khớp')
    elif s=='S13':
        title('Lệnh mẹ 10.000.000 cp → hàng nghìn lệnh con')
        for i in range(19):box(14+i*24,176,22,11,S,L)
        for x in range(30,460,96):box(x,187,9,13,S)
        for i in range(7):txt(136+i*48,213,'−1' if i==3 else '+1',13,R if i==3 else G)
        def elephant(x,k):
            y=175-25*k
            for j in (3,20):box(x+j*k,y+14*k,6*k,(11-(t+j)%2)*k,M,B)
            oval(x+12*k,y+7*k,12*k,ink);oval(x+12*k,y+7*k,11*k,M)
            box(x,y,27*k,18*k,M,B);box(x+k,y+k,13*k,2*k,W);box(x+k,y+15*k,23*k,2*k,teal);box(x+19*k,y-3*k,14*k,17*k,M,B)
            oval(x+20*k,y+5*k,7*k,teal,B);oval(x+19*k,y+5*k,5*k,sky);box(x+25*k,y+12*k,5*k,2*k,W);box(x+28*k,y+2*k,2*k,2*k,B)
            line([(x+31*k,y+10*k),(x+31*k,y+19*k),(x+36*k,y+17*k)],M,4*k)
        elephant(12,3)
        for j in range(7):
            x=133+j*48
            c=R if j==3 else G
            oval(x,193,4,c,ink)
            for u in (-4,0,4):oval(x+u,187,1,c)
        for j in range(6):elephant(116+j*54+t*3,1)
    elif s=='S14':
        title('Lillo & Farmer');box(25,80,430,30,E);txt(C,94,'+1   +1   +1   −1   +1   +1   …',16,G,True)
        txt(146,141,'C(k) = Corr(εₜ, εₜ₊ₖ)',14,W,True)
        txt(146,173,'+1   Mua chủ động',12,G)
        txt(146,195,'−1   Bán chủ động',12,R)
        for i in range(13):
            h=int(72/(1+i*.24));box(289+12*i,199-h,8,h,Y)
        txt(362,215,'minh họa định tính',10,M)
    elif s=='S15':
        for i,z in enumerate(['Hướng lệnh: dễ đoán','Giá: vẫn khó đoán']):
            x=128+224*i;panel(x-105,56,210,164);txt(x,79,z,14)
            if i:line([(x-86+j*20,133+n) for j,n in enumerate([10,-11,4,-18,16,0,8,-14,4])],O,4)
            else:box(x-75,133,128,4,G);arrow(x+57,135)
        for i in range(6):man(278+i*29,214,1,R)
        txt(125,187,'Thanh khoản điều chỉnh',11,M)
    elif s in ('S16','S19'):


        cut=s=='S19';x=54+t*4;y=x+(79+t*18 if cut else 86+round(21*sin(t*pi/4)))
        man(x,194,t%3,O)
        path=[(x+9,171),((x+y)//2,178-int(10*sin(t*pi/4))),(y,174)]
        line(path if not cut or t<2 else path[:2],Y,2)
        if cut and t>=2:line([(y-32,189),(y,174)],Y,2)
        draw.ellipse((y-18,191,y+18,196),stone);box(y-14,171,30,15,L,B);box(y+6,173,8,9,W);box(y+7,173,9,3,R);box(y+7,160,16,17,O,B);box(y+9,157,6,7,S);box(y+18,165,2,3,B)
        for j in (-1,1):box(y+j*(8+t%3),185,5,9,L)
        line([(y-12,174),(y-19,166+t%3)],O,3)
        if cut:
            title('Khi sợi dây đứt');txt(C,219,'Phân kỳ · Phí vay cổ phiếu · Phí giao dịch · Gọi ký quỹ',13,Y)
        else:
            man(294+t,194,t%3);man(345+t*9,194,t%3,R)
            for j,z in enumerate(['Đồng liên kết','Tương quan']):box(39+227*j,55,166,31,ink);txt(122+227*j,70,z,16)
            capsule(122,99,200,'Khoảng cách bị giữ lại',W,11)
            capsule(354,99,202,'Cùng hướng từng ngày',W,11)
            box(239,48,2,151,E)
            txt(C,217,"[NGHIÊN CỨU]  Gatev, Goetzmann & Rouwenhorst (2006) · Avellaneda & Lee (2010)",10,M)
    elif s=='S17':
        title('Sₜ = Aₜ − β·Bₜ    /    β = 1');mu,sd=a['mu'],a['sd'];rng=random.Random(102)
        for h in (-1,0,1):
            y=160-20*h;box(58,y,350,1,U if h else Y);txt(40,y,fmt(mu+h*sd,0),11)
        path=[(60+i*8,round(160-16*sin(i*.74)-rng.gauss(0,6))) for i in range(42)]
        path.append((404,int(160-(q['spread_open']-mu)*10)));line(path,G,3);oval(*path[-1],5,O)
        txt(212,94,f"z = ({q['spread_open']:g} − {mu:g}) / {sd:g} = {q['z_open']:g}",16,Y,True)
        txt(406,87,fmt(q['spread_open'],0),12,O)
        txt(C,220,f'Dữ liệu mô phỏng    /    μ = {mu:g}    σ = {sd:g}',12,M)
    elif s=='S18':convergence(t)
    elif s=='S20' and not v:console(t)
    elif s=='S20':
        x,y=(126,119) if v else (173,85)
        panel(x-105,y-34,210,156)
        for i in range(3):
            u=x-67+i*67;line([(u,y),(u,y+36),(x,y+60)],U,4)
            oval(u,y,19,G if t!=i+1 else U,B);txt(u,y,i+1,14,B)
        box(x-29,y+56,58,31,B,M);line([(x,y+80),(x+10,y+62)],O,6);txt(x,y+102,'thị trường chung',13)
        person(126 if v else 355,354 if v else 225,t)
    elif s=='S21':
        for i,z in enumerate(['Gộp dự báo → α','Tương quan → Σ','Tối ưu'][:t+1]):
            panel(21+i*148,57,142,41);txt(92+i*148,77,f'{i+1}  '+z,12,G,False,132)
        txt(C,135,'max_w  wᵀα − (λ/2)·wᵀΣw − c·|w − w_cũ|',17,Y,True)
        txt(C,182,'α: kỳ vọng    ·    Σ: hiệp phương sai    ·    w: tỷ trọng',12)
        txt(C,209,'λ: mức ngại rủi ro    ·    c: chi phí đổi vị thế',12)
    elif s=='S22':
        box(87,55,306,169,W,M);txt(240,83,'PHIẾU LỆNH',15,K)
        for i in range(4):box(115,110+i*13,147-i*11,3,M)
        oval(326,128,37,W,R);txt(326,127,'✕',42,R)
        txt(C,193,'α < chi phí → bỏ',21,B,True)
    elif s=='S23':
        title(f"{a['p']:.0%} là giả định, không phải tỷ lệ thắng của bất kỳ quỹ nào")
        items=[(f"E = {fmt(a['p'])}×{a['win']:g} − {fmt(1-a['p'])}×{a['loss']:g} = {fmt(q['ev_gross'])}",Y)]
        for k,n in q.items():
            if k.startswith('ev_net'):items.append(('Chi phí '+fmt(float(k.split('_')[-1]))+' → '+('+' if n>0 else '')+fmt(n),G if n>0 else R))
        rows(items,t+1)
    elif s=='S24':
        title('Tác động thị trường')
        poly([(117,123),(364,123),(262,175),(262,196),(218,196),(218,175)],U)
        box(117,120,247,6,Y);box(218,192,44,5,Y)
        for j in range(4+t*3):coin(141+j%12*18,111-j//12*16)
        for j in range(3-t//4):coin(215+j*23,208+t*2)
    elif s in ('S25','S25b','S31'):

        if s=='S31':
            board(22,65,186,125);oval(240,132,25,B,E);txt(240,130,'≠',32,O)
            box(0,201,480,34,ink);txt(115,218,'Jim Simons',13);txt(365,218,'Warren Buffett',13)
        else:
            title('Omaha  /  Berkshire Hathaway')
            for i in range(11):box(38+i*12,109-i%4*7,10,69+i%4*7,[E,U,S,Y][i%4],B)
            box(30,179,152,6,S)
            box(204,137,59,67,brick,S);box(209,140,49,61,S,L)
            man(234,201,0,M,True);box(230,158,7,5,sky,ink);box(238,158,6,5,sky,ink);box(198,180,74,33,W,B);box(234,181,1,31,M)
            for i in range(4):box(205,187+i*5,23,1,U)
            box(107,207,195,11,S,Y);box(150,184,17,23,R,W);box(152,186,3,18,W);box(133,205,49,3,stone);box(22,217,153,17,ink);txt(98,225,'Bối cảnh minh họa',11)
        if s!='S25b':photo('buffett.jpg',311,95,118)
    elif s=='S26':
        title('2020 · Berkshire Hathaway')
        box(32,165,119,39,S,Y);box(32,157,62,9,Y)
        for i in range(4):
            x=87+i*84+t*6;y=143-i%2*28-t*3
            line([(x-55,y+3),(x-28,y+3)],W,2)
            draw.polygon([(x-31,y-16),(x-18,y-16),(x-10,y-6),(x+20,y-6),(x+33,y+4),(x+9,y+8),(x-8,y+20),(x-23,y+20),(x-13,y+7),(x-25,y+7)],ink)
            poly([(x-28,y-11),(x-20,y-11),(x-12,y-3),(x+20,y-3),(x+29,y+3),(x-23,y+5)],M)
            poly([(x+9,y),(x-8,y+16),(x-17,y+16),(x-4,y)],W)
            for j in range(4):box(x+j*5,y,2,2,B)
        txt(C,223,'Bán toàn bộ cổ phần 4 hãng hàng không lớn của Mỹ',13)
    elif s=='S27':
        for i,(z,b) in enumerate([('Thị trường giảm','→ bán'),('Triển vọng doanh nghiệp đổi','→ đánh giá lại')]):
            x=129+i*222;panel(x-106,60,212,154);txt(x,101,['✕','✓'][i],36,[R,G][i])
            txt(x,148,z,14,W,False,200);txt(x,181,b,16,[R,G][i])
    elif s=='S28':


        layers('bg')
        box(228,115,24,94,S)
        for i in range(5):
            x=57+i*91;y=113-abs(2-i)*-11
            line([(240,176),(x,y),(x,y-46)],S,8);oval(x,y-37,37,K,U)
        layers('mid')
        for i,z in enumerate(['Đường sắt','Năng lượng','Sản xuất','Bán lẻ','Bảo hiểm']):
            x=57+i*91;txt(x,76+abs(2-i)*11,z,12,O if i==4 else W,False,87)
        panel(125,175,230,39);txt(C,194,'Berkshire Hathaway',15,Y)
    elif s=='S29':
        exchange_desk()
        man(65,129);arrow(137,100);chest(222,99);arrow(299,100)
        coin(89+t*7 if t<6 else 261+(t-6)*12,75-int(10*sin(t*pi/6)))
        for j in range(12):
            u=j*pi/6
            oval(round(388+23*cos(u)),round(97+23*sin(u)),1,W)
        oval(388,97,27,K,Y);line([(388,77),(388,97),(388+19*sin(t*pi/6),97-19*cos(t*pi/6))],W,3)
        box(0,134,480,101,ink);txt(85,149,'Đóng phí hôm nay',12);txt(365,149,'Bồi thường nhiều năm sau',12)
        txt(C,188,'Phí thu − (Bồi thường + Chi phí) > 0 → chi phí float < 0',13,Y)
        txt(C,218,'Chỉ đúng trong năm bảo hiểm có lãi',11,M)
    elif s=='S30':
        box(0,36,480,165,teal)
        for i in range(15):
            tree(16+i*34,190,48+17*(i%3))
        box(0,178,480,23,U)
        for i in range(9):
            oval(46+i*21,75-i%3*7,19,navy)
            oval(44+i*21,67-i%3*7,16,ink)
        poly([(58,80),(40,112),(56,111),(43,139),(76,103),(58,103),(70,80)],Y)
        for i in range(22):line([(32+i*9,99+i%4*4),(24+i*9,117+i%4*4)],U,2)
        box(91,140,76,46,L);poly([(71,144),(127,106),(187,144)],S);box(117,158,20,28,K)
        for x in (95,143):
            box(x,150,19,21,navy,W);box(x+3,152,13,15,Y)
            box(x+8,151,2,19,S);box(x+2,158,15,2,S)
        for j in range(6):box(81+j*7,141-j*6,94-j*14,2,brick)
        box(295,171,107,11,S);box(286,182,124,7,stone)
        box(222,152,37,6,Y)
        poly([(211,155),(229,144),(229,166)],Y);box(245,144,14,22,teal)
        chest(348,148);line([(306,123),(380,90)],Y,6)
        for j in range(5):coin(227+j*25,106+int(17*cos(j)))
        txt(126,211,'Float = nghĩa vụ phải trả',13);txt(353,211,'Tiền mặt = nhiều nguồn',13)
    elif s=='S32':txt(C,126,'Lợi thế của bạn là gì?',28)

def render(s,t):
    global canvas,draw,texts,pieces,sprite
    sprite=None;hires.clear()
    canvas=Image.new('RGBA',(Wd,H),B);draw=ImageDraw.Draw(canvas);texts=[];pieces=[]
    if s!='S32':
        if Wd==480 and s in ('S09','S11','S18','S20','S29','S30'):
            box(0,0,480,270,ink);box(0,34,480,2,O);box(0,235,480,1,Y)
        else:backdrop(s)
    scene(s,t)
    if s!='S32':
        y=49 if Wd==270 else 11
        hires.append(('LOGO',18,y,21,21));txt(70,y+10,'QuanTik',11)
        txt(187 if Wd==270 else 401,y+10,tag,10,M,False,95 if Wd==270 else 125)
    for i,z in enumerate(disclaimer):
        txt(125 if Wd==270 else 240,(362 if Wd==270 else 244)+i*(6 if Wd==270 else 10),z,5 if Wd==270 else 8,M,False,218 if Wd==270 else 450)
    if pieces:
        layers('fg');return Image.alpha_composite(Image.alpha_composite(*pieces[:2]),pieces[2])
    im=canvas.resize((Wd*4,H*4),Image.Resampling.NEAREST);overlay(im)
    if sprite:im.alpha_composite(*sprite)
    return im

logo_src=Image.open(assets/'logo.jpg').convert('RGB')
hires=[]
disclaimer=['Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán.',
            'Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.']
counts={'S23':3,'S01b':8,'S02':2,'S03':6,'S04':10,'S06':3,'S07':8,'S08':12,'S09':3,'S12':6,'S13':8,'S16':8,'S18':3,'S19':6,'S20':5,'S21':3,'S24':10,'S26':8,'S29':12}
ids=['S01','S01b','S02','S03','S03b']+[f'S{i:02}' for i in range(4,33)]+['S25b','TH1']
index=[]
sheet=Image.new('RGB',(1920,9*322),B)
for j,code in enumerate(ids):
    s=code.split('_')[0];Wd,H=(270,480) if '_' in code else (480,270);C=Wd//2
    tag='[LỊCH SỬ]' if s in 'S01 S01b S02 S03 S04 S05 S25 S25b S26 S27 S28 S29 S30 S31 S32 TH1'.split() else '[NGHIÊN CỨU]' if s in ['S11','S14','S15'] else '[GIẢ ĐỊNH]'
    sources=set();n=counts.get(s,1)
    for t in range(n):
        im=render(s,t).convert('RGB')
        if code=='TH1':im=im.resize((1280,720),Image.Resampling.LANCZOS)
        if n>1:
            folder=out/'frames'/code;folder.mkdir(exist_ok=True,parents=True)
            im.save(folder/f'{t:03}.png',compress_level=2)
    im.save(out/(code+'.png'))
    row=dict(code=code,scene=s,size=im.size,frames=n,fps=30,tag=tag,sources=['assets/real/'+p for p in sources],layers=[code+'_'+p+'.png' for p in ['bg','mid','fg']] if pieces else [])
    if sources:row.update(license='chưa xác nhận',source_record='assets/real/SOURCES.md')
    index.append(row)
    im.thumbnail((474,278),Image.Resampling.NEAREST);x=j%4*480;y=j//4*322
    sheet.paste(im,(x+(480-im.width)//2,y+33));ImageDraw.Draw(sheet).text((x+8,y+3),code,O,font(1,20))
sheet.save(out/'contact-sheet.png')
(out/'art-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2))
print(out,len(index))
