"""Render QuanTik's Simons–Buffett draft art. Run python pipeline/pixel_simons.py."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi,exp
from functools import lru_cache
from fontTools.ttLib import TTFont

import json, random, tempfile, runpy, contextlib, io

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
@lru_cache(maxsize=8192)
def text_width(f,z):return f.getlength(z)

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
            w=sum(text_width(f,z) for f,z in parts)
            if w<=width*4:break
            size-=1
        left=x*4-w/2
        for f,z in parts:
            pen.text((left,y*4+size*.34),z,font=f,anchor='ls',fill=c)
            left+=text_width(f,z)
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
    # Mascot đã được composite() đặt ở cột bên của mọi cảnh; vẽ thêm ở đây sẽ thành hai mascot.
    return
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
        x=407 if i==b//h else 35+i*31-int((1-phase)*254)
        c=R if i==b//h else [G,sky,Y][i%3]
        man(x,198,kframe%3 if phase<1 else 0,c)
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
    line([(x,round(190-101/(1+exp(-(x-144)/18)))) for x in range(50,60+int(176*phase))],G,3)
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
        elif s=='S01':frame(243,81,203,104);box(243,81,203,104,E)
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

        photo('simons.jpg',35 if v else 40,130 if v else 76,180)
        if s=='TH1':
            box(232,54,222,151,ink);lock(344,85,Y);txt(344,151,'66%/năm?',34,O,False,209);txt(344,190,'Medallion · trước phí',13);return

        x,y=(125,266) if v else (346,113)
        box(x-100,y-23,201,44,B);txt(x,y,'JIM SIMONS'[:1+int(phase*9)],26,O,True,194)
        panel(x-92,y+30,184,42);txt(x,y+44,'MEDALLION FUND',14,Y,True);txt(x,y+61,'Minh họa',8,M)
    elif s=='S02':
        title('Medallion   /   1988–2018')
        for i,(p,z) in enumerate([('~66%','trước phí'),('~39%','sau phí')][:t+1]):
            x=132+216*i;panel(x-98,83,196,117);txt(x,128,'~'+str(round(int(p[1:-1])*min(1,max(0,2*phase-i))))+'%',41,[O,G][i],True);txt(x,176,'/năm  '+z,14)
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
            dx=int(25*sin(phase*2*pi))
            poly([(x-9+dx,79),(x+9+dx,79),(x+64,188),(x-64,188)],E)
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
        for x in (106,374):box(x-2,199-round(109*phase),5,1+round(109*phase),G);box(x-21,174-round(64*phase),43,1+round(64*phase),G,ink)
        oval(279,92-t%3,13,ink);txt(279,92-t%3,'?',18,Y)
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
            if i<5-int(phase*3):man(61+i*34,175,0,G if i!=2 else [Y,E,K][min(t,2)])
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
        if code=='S13a':
            capsule(300,118-int(phase*21),158,'Giá ↑',Y,17+int(phase*6));return
        for j in range(6):elephant(116+j*54+int(54*phase),1)
    elif s=='S14':
        title('Lillo & Farmer');box(25,80,430,30,E);txt(C,94,'+1   +1   +1   −1   +1   +1   …',16,G,True)
        txt(146,141,'C(k) = Corr(εₜ, εₜ₊ₖ)',14,W,True)
        txt(146,173,'+1   Mua chủ động',12,G)
        txt(146,195,'−1   Bán chủ động',12,R)
        for i in range(1+round(12*phase)):
            h=int(72/(1+i*.24));box(289+12*i,199-h,8,h,Y)
        txt(362,215,'minh họa định tính',10,M)
    elif s=='S15':
        for i,z in enumerate(['Hướng lệnh: dễ đoán','Giá: vẫn khó đoán']):
            x=128+224*i;panel(x-105,56,210,164);txt(x,79,z,14)
            if i:line([(x-86+j*20,133+n) for j,n in enumerate([10,-11,4,-18,16,0,8,-14,4])],O,4)
            else:box(x-75,133,128,4,G);arrow(x+57,135)
        for i in range(1+int(5*phase)):man(278+i*29,214,1,R)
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
        path.append((404,int(160-(q['spread_open']-mu)*10)));path=path[:2+round(41*phase)];line(path,G,3);oval(*path[-1],5,O)
        if phase>.8:txt(212,94,f"z = ({q['spread_open']:g} − {mu:g}) / {sd:g} = {q['z_open']:g}",16,Y,True)
        if phase>.8:txt(406,87,fmt(q['spread_open'],0),12,O)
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
        if phase>.25:
            size=round(37+8*sin(phase*pi*3)*(1-phase));oval(326,128,size,W,R);txt(326,127,'✕',size,R)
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
            board(22,65,186,125);oval(240,132,25,B,E);txt(240,130,'≠',max(1,round(32*min(1,phase*2))),O)
            box(0,201,480,34,ink);txt(115,218,'Jim Simons',13);txt(365,218,'Warren Buffett',13)
        else:
            title('Omaha  /  Berkshire Hathaway')
            for i in range(11):box(38+i*12,109-i%4*7,10,69+i%4*7,[E,U,S,Y][i%4],B)
            box(30,179,152,6,S)
            box(204,137,59,67,brick,S);box(209,140,49,61,S,L)
            man(234,201,0,M,True);box(230,158,7,5,sky,ink);box(238,158,6,5,sky,ink);box(198,180,74,33,W,B);box(234,181,1,31,M)
            for i in range(4):box(205,187+i*5,23,1,U)
            box(107,207,195,11,S,Y);box(150,184,17,23,R,W);box(152,186,3,18,W);box(133,205,49,3,stone);box(22,217,153,17,ink);txt(98,225,'Bối cảnh minh họa',11)
        if s=='S25':
            # Moving page, portrait held still.
            edge=234+round(34*cos(phase*pi))
            poly([(234,180),(edge,177-int(14*sin(pi*phase))),(edge,207),(234,212)],cream)
            for j in range(3):line([(234,185+j*5),(edge,182+j*5-int(11*sin(pi*phase)))],stone)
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
            if i and phase<.42:continue
            x=129+i*222;panel(x-106,60,212,154);txt(x,101,['✕','✓'][i],36,[R,G][i])
            txt(x,148,z,14,W,False,200);txt(x,181,b,16,[R,G][i])
    elif s=='S28':



        box(228,115,24,94,S)
        for i in range(1+round(4*phase)):
            x=57+i*91;y=113-abs(2-i)*-11
            line([(240,176),(x,y),(x,y-46)],S,8);oval(x,y-37,37,K,U)

        for i,z in enumerate(['Đường sắt','Năng lượng','Sản xuất','Bán lẻ','Bảo hiểm']):
            if i>round(4*phase):continue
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
        if code!='S29' or phase>=.25:txt(C,188,'Phí thu − (Bồi thường + Chi phí) > 0 → chi phí float < 0',13,Y)
        if code!='S29' or phase>=.25:txt(C,218,'Chỉ đúng trong năm bảo hiểm có lãi',11,M)
    elif s=='S30':
        box(0,36,480,165,teal)
        for i in range(15):
            tree(16+i*34,190,48+17*(i%3))
        box(0,178,480,23,U)
        for i in range(1+round(8*phase)):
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
        for j in range(round(5*phase)):coin(227+j*25,106+int(17*cos(j)))
        txt(126,211,'Float = nghĩa vụ phải trả',13);txt(353,211,'Tiền mặt = nhiều nguồn',13)
    elif s=='S32':txt(C,126,'Lợi thế của bạn là gì?',28)

def render(s,t):
    global canvas,draw,texts,pieces,sprite
    sprite=None;hires.clear()
    canvas=Image.new('RGBA',(Wd,H),B);draw=ImageDraw.Draw(canvas);texts=[];pieces=[]
    if s!='S32':
        if Wd==480 and s in ('S09','S11','S18','S20','S29','S30'):
            box(0,0,480,270,ink);box(0,34,480,2,O);box(0,235,480,1,Y)
        elif s in counts or s in originals:backdrop(s)
        else:box(0,0,480,270,ink);box(0,34,480,2,O);box(0,235,480,1,Y)
    if code.startswith('P') or code in redrawn:
        v4(code,kframe)
    elif code=='S08c':
        exchange_desk()
        title('Khối lượng chờ mua')
        b,h=a['bid_q'],a['ask_q']
        for i in range(b//h):
            x=59+i*44
            man(x,170,kframe%2,G)
            box(x-11,145,22,14,cream,S)
            txt(x,151,str(h),8,ink,True,20)
        txt(C,202,f'{b//h} × {h} = {b} cổ phiếu',17,G)
    elif code=='S28d':
        regional_view(random.Random(10))
        # regional_view phủ cả thanh tiêu đề và dải dưới: vẽ lại hai dải này
        box(0,0,Wd,36,ink);box(0,34,Wd,2,O);box(0,235,Wd,35,ink);box(0,235,Wd,1,Y)
        title('Đường sắt và năng lượng')
        for x in (64,229,390):
            line([(x-18,191),(x,84),(x+18,191)],ink,4)
            for i in range(4):
                y=105+i*22
                line([(x-12,y),(x+12,y+19)],ink,2)
                line([(x+12,y),(x-12,y+19)],ink,2)
            box(x-32,90,64,4,ink)
            if x<390:
                wire=[(x+u,94+int(19*sin(u*pi/164))) for u in range(165)]
                line(wire,ink,2)
                oval(*wire[int(160*phase)],4,Y)
        box(0,193,480,42,ink)
        txt(C,212,'Nhiều nguồn tạo ra lợi nhuận',14)
    elif code=='S31c':
        office(random.Random(28))
        board(21,64,190,120)
        paper(293,76,119,111,Y)
        box(240,36,3,199,Y)
        capsule(117,207,190,'Dữ liệu và xác suất',W,13)
        capsule(360,207,204,'Giá trị doanh nghiệp',W,13)
        line([(310,146),(310+int(82*phase),146)],brick,3)
    elif code=='S03e':
        exchange_desk()
        title('Tài sản cuối = ban đầu')
        for i,(x,f) in enumerate([(98,1),(240,1+a['r'][0]),(382,1+q['geo_mean'])]):
            if i>round(phase*2):continue
            for j in range(round(5*f)):coin(x,184-10*j)
            txt(x,211,['Ban đầu','Sau năm đầu','Sau năm thứ hai'][i],12)
            if i:arrow(x-71,152,[Y,G,R][i])
    elif code=='S03f':
        exchange_desk()
        title('Medallion  /  1988–2018')
        txt(240,117,'~66%   →   ~39%',29,Y,True)
        txt(240,160,'Trước phí                 Sau phí',14)
        txt(240,211,'Mức phí thay đổi theo thời gian  ·  Zuckerman (2019)',11,M)
    elif code=='S19a':
        exchange_desk()
        title('Bản tin  /  Thâu tóm')
        # Explicit scenario levels in paragraph 34, not observations.
        import re
        line34=[z for z in (ep/'script.md').read_text().splitlines() if z.startswith('> ')][34]
        levels=list(map(int,re.search(r'từ (\d+) lên (\d+), (\d+)',line34).groups()))
        assert levels[0]==q['spread_open']
        for i,n in enumerate(levels):
            if phase>=i*.32:
                x=112+i*130
                box(x-41,209-3*n,82,3*n,[G,Y,R][i])
                txt(x,194-3*n,n,17,W,True)
        txt(C,221,'Chênh lệch phân kỳ',12)
    elif code=='S24a':
        exchange_desk()
        title('Tác động thị trường')
        for i in range(4):
            y=186-i*29
            box(94,y,60+i*61,21,teal)
            box(94,y,1+int((60+i*61)*min(1,max(0,4*phase-i))),21,O)
        cost=max(float(key.split('_')[-1]) for key in q if key.startswith('ev_net_cost_'))
        net=q[f'ev_net_cost_{cost}']
        txt(240,221,f'Chi phí {fmt(cost)} → {fmt(net)} USD / lệnh',14,Y)
    elif code=='S15b':
        exchange_desk()
        for i,label in enumerate(['Dự báo hướng lệnh','Kiếm được tiền']):
            panel(20+i*255,85,185,100)
            txt(112+i*255,135,label,14,W,False,174)
        txt(C,135,'≠',26+round(4*phase),O)
    elif code=='S05a':
        office(random.Random(22))
        for i,z in enumerate(['Toán học','Vật lý','Khoa học máy tính']):
            x=86+i*151
            man(x,185+int(3*sin(kframe+i)),kframe%3,[Y,G,R][i])
            capsule(x,101,142,z)
        txt(240,219,'Minh họa',11)
    elif s in originals:scene(s,t)
    else:insert(s,t)
    if s in ('S16a','S16b','S31b','S28b'):
        box(0,0,480,36,ink);box(0,34,480,2,O)
        box(0,235,480,35,ink);box(0,235,480,1,Y)
    if s!='S32':
        y=49 if Wd==270 else 11
        hires.append(('LOGO',18,y,21,21));txt(70,y+10,'QuanTik',11)
        txt(398,y+10,tag,9,M,False,65)
    for i,z in enumerate(disclaimer):
        txt(125 if Wd==270 else 240,(362 if Wd==270 else 244)+i*(6 if Wd==270 else 10),z,5 if Wd==270 else 8,M,False,218 if Wd==270 else 450)
    if pieces:
        layers('fg');return Image.alpha_composite(Image.alpha_composite(*pieces[:2]),pieces[2])
    im=canvas.resize((Wd*4,H*4),Image.Resampling.NEAREST);overlay(im)

    return im

logo_src=Image.open(assets/'logo.jpg').convert('RGB')
hires=[]
disclaimer=['Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán.',
            'Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.']
counts={'S23':3,'S01b':8,'S02':2,'S03':6,'S04':10,'S06':3,'S07':8,'S08':12,'S09':3,'S12':6,'S13':8,'S16':8,'S18':3,'S19':6,'S20':5,'S21':3,'S24':10,'S26':8,'S29':12}
# V3 inserts. The shot list lives in timeline.json, independent of audio lengths.
from host_actions import library
timeline=json.loads((ep/'timeline.json').read_text())
sprites=out/'sprites'
sprites.mkdir(exist_ok=True)
poses=library(sheet_src,sprites)
fit=set('S01 S02 S03b S06 S09 S11 S12a S14 S17 S18 S21 S23 S29b S29e'.split())
once=set('S01b S01d S03c S04 S07 S08a S08 S08b S10 S12 S13a S15a S19a S19 S20a S20b S22 S24 S24b S26 S27 S28 S30 S31'.split())
gestures={}
for act,codes in {
 'walk_in_left':'03b2 04a 08a 13a 15a 24b 28b',
 'walk_in_right':'04b 12b 16b 25 31a',
 'surprise':'02 08b 13b 19 20b 28a 30',
 'think':'01b 03a 07b 10 12 16a 24 31',
 'write':'03b2 03c 09a 11a 14a 16c 18a 25c 29a',
 'nod':'03 09 13 16 17 18 23 28 29',
 'shrug':'03b 10a 15b 19a 24c 27 31e',
 'talk':'01 05 06b 07 12b 16d 23a 25b 30b 31c'
}.items():
    for suffix in codes.split():gestures['S'+suffix]=act

def paper(x,y,w,h,c):
    box(x+4,y+5,w,h,ink)
    box(x,y,w,h,cream,stone)
    box(x+5,y+6,w-10,5,c)
    for v in range(17,h-4,6):box(x+6,y+v,w-12-v%11,2,stone)

def scope(x,y,r):
    line([(x+r//2,y+r//2),(x+r+14,y+r+14)],ink,10)
    line([(x+r//2,y+r//2),(x+r+14,y+r+14)],Y,5)
    draw.ellipse((x-r,y-r,x+r,y+r),outline=ink,width=6)
    draw.ellipse((x-r+2,y-r+2,x+r-2,y+r-2),outline=cream,width=3)

def insert(s,k):
    u=(1-cos(pi*k/11))/2
    j=round(5*sin(k*pi/6))
    exchange_desk()
    if s in ('S16f','S16g','S16h'):
        title({'S16f':'Gatev, Goetzmann & Rouwenhorst · 2006','S16g':'Hai đường giá chuẩn hóa','S16h':'Avellaneda & Lee · 2010'}[s])
        for i in range(2 if s!='S16h' else 5):
            points=[(48+x,round(150+23*sin(x/44)+12*cos(x/27+i)+10*i-6)) for x in range(2,160+22*k)]
            line(points,[Y,G,R,sky,O][i],3)
            oval(*points[-1],4,W)
        txt(C,219,'Minh họa định tính',11,M)
    elif s=='S01c':
        frame(36,53,408,163);box(36,53,408,163,E)
        capsule(240,75,330,'Hình học vi phân',Y,16)
        for i in range(6):
            line([(96+x,143+int(24*sin(x/37+i*.34))) for x in range(2,35+23*k)],W,1)
        box(131+23*k,138+int(24*sin((35+23*k)/37)),11,3,W)
    elif s in ('S01d','S03a','S24b'):
        title('Renaissance Technologies' if s!='S24b' else 'Medallion Fund')
        frame(99,87,282,114);box(99,87,282,114,B)
        w=141 if s=='S03a' else 16+int(125*min(1,u*1.5))
        for x in (99,381-w):
            panel(x,87,w,114)
            for i in range(3):box(x+4,100+34*i,8,12,M)
        if w==141:
            lock(240,132,Y)
            for i in range(10):oval(109+i*28,196-(k+i)%7,1,M)
        if s=='S24b':capsule(240,211,378,'Đóng với nhà đầu tư bên ngoài',Y,14)
    elif s in ('S03b2','S03c','S04a','S18a','S18b','S25c'):
        office(random.Random(3))
        box(0,76,480,159,S)
        for i in range(80):box(i*47%480,79+i*39%153,29,1,stone)
        if s=='S04a':
            title('Phòng giải mã  /  IDA')
            paper(147-k,79,191,79,ink);panel(102,143,276,72)
            for i in range(36):box(126+i%12*19,158+i//12*16+(3 if i==k*3 else 0),14,10,W if i!=k*3 else O)
        else:
            labels={'S03c':['Tài liệu lịch sử','Nghiên cứu công khai','Mô hình toán'],
                    'S03b2':['Long Island','Sổ tay'],'S25c':['Báo cáo tài chính','Triển vọng'],
                    'S18a':[f"Bán khống A · {a['a0']:g}",f"Mua B · {a['b0']:g}"],
                    'S18b':[f"A   {a['a0']:g} → {a['a1']:g}",f"B   {a['b0']:g} → {a['b1']:g}"]}[s]
            for i,z in enumerate(labels):
                w=444//len(labels);x=18+i*w;y=91+int(77*max(0,1-(k-2*i)/5)) if s=='S03c' else 91+j*(i-1)
                paper(x+6,y,w-14,108,[R,G,Y][i])
                if s=='S03b2' and i==0:
                    box(x+9,y+5,w-20,97,sea)
                    poly([(x+16,y+83),(x+96,y+60),(x+134,y+61),(x+202,y+47),(x+178,y+68),(x+33,y+92)],G)
                    oval(x+112,y+68,5+j//3,R,W)
                capsule(x+w//2,y+35,w-12,z,W,14)
    elif s=='S06b':
        panel(24,67+j,432,135)
        txt(240,111+j,'Giả thuyết minh họa,',19,Y)
        txt(240,154+j,'không phải mô hình của Medallion',16)
    elif s in ('S07b','S08a'):
        for x in [150,330]:
            box(x-3,63,6,147,G);box(x-38,91,76,81,G,W)
        if s=='S07b':scope(150+round(180*u),121+j,51)
        else:
            line([(150,90),(137,117),(158,142),(135,174)][:2+k//4],ink,4)
            for i in range(14):box(150+int(u*98*cos(i)),133+int(u*70*sin(i)),7,7,G,W)
    elif s in ('S08b','S08c'):
        title('Hàng chờ bên bán')
        x=int(62+262*u) if s=='S08b' else 320
        man(x,190,k%3,G)
        for i in range(2):
            y=167-i*63
            if i or x<290:
                panel(305,y-29,139,53)
                txt(375,y,fmt(a['ask_px']+i*q['spread_tick']),17,R,True)
        if x>=290:arrow(269,103,Y)
        txt(240,217,f"Khớp {a['ask_q']} cổ phiếu",14,Y)
    elif s=='S11a':
        title('Gould & Bonart  /  Minh họa')
        panel(140,79,200,109)
        line([(160+i,155-int(48/(1+exp(-(i-80)/17)))) for i in range(155)],G,3)
        for x in (105,370):man(x,199,k%2,Y)
        scope(182+8*k,142,20)
    elif s in ('S12a','S12c'):
        title('Kiểm định theo thời gian')
        for i,z in enumerate(['Ước lượng','Kiểm tra ngoài mẫu']):
            x=29+i*214
            panel(x,95,208,80)
            txt(x+104,131,z,14,[Y,G][i])
        box(29,184,int(415*u)+1,6,G)
        box(239,84,3,119,O)
    elif s=='S12b':
        oval(300,134,74,ink,cream)
        for i in range(12):oval(300+int(62*sin(i*pi/6)),134-int(62*cos(i*pi/6)),3,Y)
        line([(300,90),(300,134),(300+int(50*sin(k*pi/6)),134-int(50*cos(k*pi/6)))],W,4)
        man(50+k*18,202,k%3,B)
    elif s in ('S14a','S14b'):
        title('Dấu của giao dịch chủ động')
        box(17,101,446,62,cream)
        for i in range(8):
            pos=48+i*56-k*2
            txt(pos,130,'−1' if i%4==3 else '+1',19,S if i%4==3 else K,True,52)
        txt(C,195,'+1 mua chủ động     /     −1 bán chủ động',14)
    elif s in ('S16a','S16b'):
        skyline(random.Random(44),190);park(random.Random(13))
        if s=='S16a':
            for x,z in [(129,'A'),(340,'B')]:
                oval(x,123,47,ink);txt(x,123,z,26,Y)
                scope(x+j,123,47)
        else:
            for i,z in enumerate(['Cùng hướng','Xa dần']):
                x=170+i*100+(2*i-1)*k*7
                man(x,187-k*3,k%3,[R,G][i]);capsule(126+224*i,65,165,z)
    elif s in ('S16c','S16f','S16g','S16h'):
        for y in (47,139):
            for i in range(38):
                box(i*13,y+i%8,12,80-i%8,[S,teal,brick,U][i%4],ink)
                box(i*13+2,y+19,8,3,Y)
            box(0,y+80,480,8,stone)
        for i,z in enumerate(['Gatev, Goetzmann & Rouwenhorst · 2006','Avellaneda & Lee · 2010']):
            panel(46,64+i*90,388,53)
            txt(C,90+i*90,z,14,Y if (s=='S16f' or s=='S16c' and k<6)==(i==0) else W)
            box(61,106+i*90,45+23*k,2,O)
    elif s=='S20a':
        console(k)
        for i in range(3):
            if k<i*4:oval(65+86*i,89,18,E)
    elif s in ('S23b','S28a'):
        title('Tiền mặt' if s=='S28a' else f"Chi phí 1,50 → +{fmt(q['ev_net_cost_1.5'])}")
        for i in range(9):
            x=151+i*22
            for m in range((8-abs(i-4))+k//4 if s=='S28a' else 1+k//3):coin(x,210-10*m)
        if s=='S23b':line([(136,102),(136,221),(343,221),(343,102)],sky,4)
        coin(228,89+k*9)
    elif s in ('S29a','S30b'):
        if s=='S29a':
            taxi(74,164);chest(350,148);coin(150+int(u*146),140-int(35*sin(pi*u)))
            txt(C,83,'Đóng phí bảo hiểm',18)
        else:
            for i,z in enumerate(['Float = nghĩa vụ','Tiền mặt = nhiều nguồn']):
                x=240+(2*i-1)*(58+int(u*58))
                box(x-46,89,92,70,S,Y)
                for m in range(4):coin(x-31+m*21,120)
                capsule(120+i*240,190,216,z,W,14)
    elif s=='S28b':
        regional_view(random.Random(9))
        for x in [152,264,376]:
            box(x,78,6,118,ink);box(x-20,87,46,5,ink)
            line([(x,87),(x+55,108),(x+112,87)],B,2)
        box(31,94,98,78,brick);box(42,54,19,68,S)
        for i in range(4):oval(54+i*15+j,51+i%2*6,7,M)
        box(0,210,480,14,ink)
        for i in range(5):
            x=i*103+k*9-105
            box(x,167,100,39,brick,ink);box(x+5,170,90,4,Y)
            for dx in (14,78):oval(x+dx,206,7,B,M)
    elif s in ('S31a','S31c'):
        for x,name,label in [(35,'simons.jpg','Jim Simons'),(300,'buffett.jpg','Warren Buffett')]:
            w=178 if x==35 else 118
            photo(name,x,97,w);txt(x+w//2,212,label,13)
        txt(C,68,'Hai cách tìm lợi thế',17,Y)
        txt(256,141,'≠',27,O)
    else:raise KeyError(s)

# Cutaways keep the same props as the neighbouring wide shot.
alternates={
'03e':'03b','03f':'02','05a':'11a','09a':'09','10a':'09','11b':'09','11c':'11','12d':'12',
'13a':'13','13b':'13','14c':'14','15a':'15','15b':'10','15c':'15','16d':'16b','16e':'16',
'17a':'17','17b':'17','18c':'18','19a':'17','19b':'19','21a':'21','21b':'21','22a':'22','23a':'23','23c':'23',
'24a':'24','24c':'24','26a':'26','26b':'26','28c':'28','28d':'28','29b':'29','29d':'29a','29e':'29',
'30a':'30','30c':'30b','31d':'31b','31e':'31','31f':'31c'}
alternates={'S'+k:'S'+v for k,v in alternates.items()}
originals=set(['S01b','S03b','S25b','TH1']+[f'S{i:02}' for i in range(1,33)])
research=set('S11a S11 S11c S14 S14c S15 S15c S16c S16f S16g S16h'.split())
history=set('S01 S01b S01c S01d S02 S03 S03a S03f S04 S04a S04b S05 S05a S24b S25 S25b S25c S26 S26a S26b S27 S28 S28b S28c S28d S29 S29b S29e S30 S30b S31 S31a S31c S31f TH1'.split())
# V4. Props are drawn on the 480×270 stage, separately from the unmodified host.
redrawn = {"S04b", "S15a", "S20b", "S31b"}
history.update(
    "P00a P05a P09a P09b P09c P10a P11a P12a P43c P46a P46b P46c P48a P49a P54a".split()
)
research.update("P19a P19b P19c P25a P25b P35b".split())
once.update(
    "P07a P08a P09c P11a P20b P20c P22a P24b P24c P26a P36a P37a P39a P46c P46b P50a P52b P53a".split()
)
fit.update("P09b P56a P19c P25b P26b P31a P33a P33b P35b P38b P43a P50b P51b P51c P54a".split())
for act, keys in {
    "think": "P05a P13a P21a P29b P36b P43b P48a",
    "write": "P07a P19a P24a P25a P35a P50a P53a",
    "surprise": "P20c P26a P27a P39a P52a",
    "nod": "P11a P12a P15a P23a P46a P49a P54a",
    "talk": "P09b P35b P46c P56b S04b",
}.items():
    gestures.update(dict.fromkeys(keys.split(), act))
gestures["P20a"]="walk_in_left"


def dial(x, y, r, t):
    for d, c in [(r + 4, ink), (r + 2, sun), (r, cream)]:
        oval(x, y, d, c)
    for i in range(12):
        b = i * pi / 6
        box(
            x + round((r - 5) * cos(b)) - 1, y + round((r - 5) * sin(b)) - 1, 3, 3, navy
        )
    for f, l, c in [(t, r - 9, brick), (t / 12 + 2, r // 2, ink)]:
        line([(x, y), (x + round(l * sin(f)), y - round(l * cos(f)))], c, 4)
    oval(x, y, 4, O, ink)


def vault(x, y, r):
    frame(x - r, y - r, 2 * r, 2 * r)
    box(x - r, y - r, 2 * r, 2 * r, navy, sky)
    for i in (-1, 1):
        for h in (-1, 1):
            oval(x + i * (r - 6), y + h * (r - 6), 3, cream, B)
        box(x - r - 5, y + i * r // 2 - 6, 10, 14, M, B)
    for d, c in [(r - 5, ink), (r - 9, teal), (r - 14, navy)]:
        oval(x, y, d, c, ink)
    lock(x, y - 4, Y)


def cal(x, y, label, t):
    box(x - 62, y - 44, 130, 102, ink)
    box(x - 65, y - 48, 130, 102, cream, S)
    box(x - 64, y - 47, 128, 23, brick)
    for i in range(-2, 3):
        box(x + 23 * i - 3, y - 54, 6, 15, W, ink)
    for i in range(5):
        box(x - 54 + i * 23, y + 30, 17, 12, stone)
    txt(x, y + 4, label, 18, ink, False, 117)
    h = int(95 * t)
    if 0 < h < 95:
        box(x - 65, y + 54 - h, 130, 5, W, stone)
        poly([(x + 48, y + 58 - h), (x + 64, y + 58 - h), (x + 64, y + 44 - h)], Y)


def sack(x, y):
    poly([(x - 16, y - 26), (x + 16, y - 26), (x + 7, y - 13), (x - 7, y - 13)], O)
    draw.ellipse((x - 23, y - 16, x + 23, y + 23), sun, ink, 2)
    box(x - 11, y - 17, 22, 5, S)
    oval(x - 13, y - 3, 4, cream)
    txt(x, y + 4, "$", 20, S, True, 36)


def cover(x, y):
    line([(x, y), (x, y + 58), (x + 8, y + 63), (x + 15, y + 55)], ink, 7)
    draw.pieslice((x - 87, y - 48, x + 87, y + 50), 180, 360, O, ink, 2)
    for d in (60, 32):
        draw.pieslice(
            (x - d, y - 48, x + d, y + 50),
            180,
            360,
            cream if d == 60 else brick,
            ink,
            2,
        )
    oval(x, y - 49, 4, ink)
    capsule(x, y - 23, 108, "Bảo hiểm", W, 14)


def gear(x, y, r, b):
    for i in range(10):
        f = b + i * pi / 5
        line([(x, y), (x + round(r * cos(f)), y + round(r * sin(f)))], sun, 10)
    oval(x, y, r - 6, O, ink)
    oval(x, y, r - 11, Y, S)
    oval(x, y, r // 3, ink)
    oval(x, y, 5, sky)


def v4(s, k):
    u = (1 - cos(pi * k / 11)) / 2
    angle = k * pi / 6
    j = round(5 * sin(angle))
    rng = random.Random(s)

    def move(a, b):
        return round(a + (b - a) * u)

    def note(z):
        capsule(240, 217, 400, z, cream, 13)

    def spark(x, y, r):
        for i in range(8):
            f = i * pi / 4 + angle / 5
            line(
                [(x + int(l * cos(f)), y + int(l * sin(f))) for l in (r, r + 8)], sun, 3
            )

    def desk():
        regional_view(rng)
        office(rng)
        box(0, 0, 480, 36, ink)
        box(0, 34, 480, 2, O)
        box(0, 235, 480, 35, ink)
        box(0, 235, 480, 1, Y)

    exchange_desk()
    if s == "S04b":
        desk()
        frame(95, 52, 290, 83)
        box(95, 52, 290, 83, E)
        txt(240, 72, "Stony Brook", 19, cream)
        txt(216, 105, "∫   α ∧ β     Σ    λ", 17, G)
        man(296, 157, 0, navy)
        line([(289, 132), (246, 106 + j)], cream, 2)
        box(272, 135, 52, 26, S, ink)
        box(268, 132, 60, 6, L, ink)
        for i in range(3):
            for x in range(18, 485, 38):
                if abs(x - 240) < 23 + i * 6:
                    continue
                y = 162 + i * 27
                box(x - 17, y + 5, 35, 16, rng.choice([teal, brick, navy]), ink)
                oval(x, y, 10 + i, rng.choice([S, ink, stone]), B)
                box(x - 18, y + 12, 37, 9, S, ink)
                box(x - 17, y + 13, 35, 2, L)
        capsule(240, 218, 92, "Minh họa")
    elif s == "S15a":
        backdrop("S07")
        box(0, 152, 480, 83, navy)
        for x in range(-240, 760, 60):
            line([(240, 152), (x, 235)], teal, 2)
        for y in [158, 171, 193, 227]:
            box(0, y, 480, 2, teal)
        poly(
            [
                (12, 176),
                (340, 176),
                (340, 158),
                (455, 191),
                (340, 224),
                (340, 206),
                (12, 206),
            ],
            G,
        )
        txt(235, 190, "Dòng mua", 19, ink)
        for x in range(20, 145, 36):
            line([(x + k * 3, 182), (x + k * 3 + 9, 191), (x + k * 3, 200)], ink, 4)
        box(365, 182, 29, 21, brick, ink)
        box(366, 182, 27, 4, Y)
        if k >= 7:
            spark(378, 166, 12 + k)
    elif s == "S20b":
        title("Thị trường chung")
        for i, c in enumerate([G, sun, R]):
            p = [(25, 95 + i * 50), (118, 95 + i * 50), (171, 145), (232, 145)]
            line(p, B, 14)
            line(p, c, 8)
            oval(25, 95 + i * 50, 9, c, W)
        panel(224, 82, 177, 125)
        box(248, 98, 132, 92, teal, B)
        for y in (116, 171):
            oval(282, y, 10, Y, B)
        line([(282, 171), (282 + move(0, 48), 116)], cream, 9)
        box(258 + move(0, 48), 107, 51, 17, brick, B)
        spark(220, 144, 14 + j)
        line([(226, 145), (211, 122 + j), (217, 123 + j), (198, 98 + j)], W, 3)
    elif s == "S31b":
        box(0, 36, 480, 199, sky)
        cloud(310, 53, 2)
        for i in range(4):
            y = 84 + i * 10
            box(0, y, 480, 11, navy)
            for x in range(0, 480, 7):
                oval(x, y, 3, rng.choice([cream, O, teal, W]))
        box(0, 124, 480, 111, brick)
        for y in range(130, 236, 32):
            box(0, y, 480, 2, cream)
        for x in range(315, 335, 5):
            for y in range(125, 235, 5):
                box(x, y, 5, 5, W if (x + y) % 10 else ink)
        for x, z in [(325, "100 m"), (90, "km 42")]:
            box(x, 77, 4, 56, ink)
            capsule(x, 70, 105, z, Y, 16)
        man(200 + k * 12, 192, k % 3, G)
        man(93 + k * 6, 221, 2 - k % 3, sky)
    elif s == "P00a":
        backdrop("S07")
        taxi(35 + 25 * k, 216)
        panel(115, 65, 260, 97)
        txt(245, 93, "Phố Wall", 22, Y)
        txt(245, 132, "Ai vượt qua Buffett?", 17)
    elif s == "P05a":
        for r, c in [
            (142, teal),
            (128, ink),
            (121, navy),
            (113, stone),
            (107, cream),
            (102, S),
            (96, Y),
            (91, ink),
        ]:
            oval(240, 135, r, c)
        for i in range(16):
            f = i * pi / 8
            oval(240 + round(116 * cos(f)), 135 + round(116 * sin(f)), 4, ink)
        oval(240, 110, 49, sun)
        poly([(223, 130), (257, 130), (279, 207), (201, 207)], sun)
        oval(240, 110, 44, B)
        poly([(226, 130), (254, 130), (273, 202), (207, 202)], B)
        for i in range(9):
            y = 80 + (i * 12 + k * 2) % 108
            txt(
                240,
                y,
                ["x(t)", "λ + α", "{ β }"][i % 3],
                10,
                G,
                True,
                31 if y > 142 else 48,
            )
    elif s in ("P07a", "P08a"):
        box(24, 45, 432, 180, S, cream)
        box(32, 53, 416, 164, stone, S)
        for i in range(600):
            box(rng.randrange(34, 445), rng.randrange(55, 215), 2, 1, L)
        if s == "P07a":
            for i, x in enumerate([110, 240, 370]):
                h = int(91 * min(1, max(0, (k - 2 * i) / 7)))
                box(x - 51, 152, 102, 58, S, B)
                box(x - 51, 144, 45, 10, Y)
                paper(x - 35, 155 - h, 71, 73, [teal, brick, G][i])
                box(x - 52, 161 + h // 5, 104, 55 - h // 5, Y, S)
                if h == 91:
                    oval(x, 68, 5, brick, ink)
        else:
            vault(354, 122, 48)
            capsule(354, 195, 140, "Medallion", Y, 16)
            for i, (x, y) in enumerate([(93, 91), (189, 129), (104, 172)]):
                if k >= i * 3:
                    line([(x, y - 22), (min(300, x + (k - 3 * i) * 50), 119)], brick, 4)
                    box(x - 32, y - 23, 64, 49, cream, S)
                    oval(x, y, 18, ink)
                    txt(x, y, str(i + 1), 18, Y)
                    oval(x, y - 22, 5, R, S)
    elif s == "P09a":
        desk()
        panel(74, 81 - j, 332, 115)
        txt(240, 111 - j, "2 điều về con số", 19)
        txt(240, 156 - j, "66%", 35, sun, True)
    elif s in ("P09b", "P56a"):
        times = s == "P56a"
        title("Kỳ đo khác nhau" if times else "Hai cách tính")
        for i, z in enumerate(
            ["Medallion", "Berkshire"]
            if times
            else ["Trung bình theo năm", "Tốc độ lãi kép"]
        ):
            y = 110 + 70 * i
            w = move(65, [220, 375][i] if times else [370, 213][i])
            txt(240, y - 16, z, 15)
            box(43, y, w, 30, [sun, G][i], B)
            for x in range(50, 43 + w - 2, 8):
                box(x, y + 1, 2, 14 if (x - 50) % 40 == 0 else 8, ink)
    elif s == "P09c":
        desk()
        box(110, 57, 260, 139, teal, ink)
        panel(119, 67, 240, 53)
        txt(240, 93, "66 − phí" if k < 7 else "66 − phí   ≠ 39?", 21, sun)
        for i in range(24):
            box(
                128 + i % 8 * 29,
                128 + i // 8 * 19,
                25,
                16,
                O if i == k * 2 else cream,
                ink,
            )
        note("Phí thay đổi qua 30 năm")
    elif s == "P10a":
        title("Hình học Chern – Simons")
        for i in range(29):
            line(
                [
                    (
                        x,
                        round(
                            145
                            + (i - 14) * 3 * cos(x / 96)
                            + 28 * sin(x / 48 + angle / 3 + i / 18)
                        ),
                    )
                    for x in range(44, 440, 3)
                ],
                G if i % 4 else sun,
                2,
            )
        note("Minh họa")
    elif s == "P11a":
        regional_view(rng, True)
        box(96, 52, 288, 183, brick, ink)
        for y in range(58, 235, 9):
            box(96, y, 288, 2, S)
        box(85, 46, 310, 12, ink)
        box(142, 65, 196, 169, cream, S)
        for x in [149, 244]:
            box(x, 70, 88, 165, navy, ink)
            box(x + 6, 76, 76, 119, teal, sky)
            line([(x + 8, 161), (x + 52, 77)], sky, 4)
            box(x + 40, 175, 6, 29, Y)
        y = move(86, 134)
        line([(139, y), (240, 70), (341, y)], ink, 3)
        panel(75, y - 17, 330, 36)
        txt(240, y, "Renaissance Technologies · 1982", 16, Y)
        note("Minh họa")
    elif s in ("P12a", "P13a"):
        desk()
        vault(343, 130, 63)
        if s == "P12a":
            man(154, 175, 0, navy)
            line([(164, 151), (170, 143), (162, 132)], L, 5)
            for r in [23, 28]:
                draw.arc((154 - r, 134 - r, 154 + r, 134 + r), 320, 385 + j, cream, 2)
            capsule(154, 101, 110, "Minh họa")
            note("Mô hình không công bố")
        else:
            panel(28, 60, 203, 128)
            gear(101, 121, 43, angle / 10)
            gear(166, 145, 32, -angle / 10)
            scope(105 + 4 * j, 115, 41)
            capsule(131, 204, 165, "Cách tư duy", Y, 15)
    elif s in ("P15a", "P24b", "P24c"):
        buyer = s == "P24b"
        seller = s == "P24c"
        backdrop("S07")
        x = 156 if seller else 322
        box(x - 93, 86, 186, 113, cream, ink)
        for i in range(10):
            box(
                x - 95 + 19 * i,
                79,
                19,
                24,
                cream if i % 2 else teal if seller else brick,
                ink,
            )
        man(x, 166, 0, navy)
        box(x - 96, 149, 192, 53, S, ink)
        capsule(
            x,
            172,
            178,
            "Giá mua" if seller else "Giá chào" if buyer else f"{a['ask_q']} cổ phiếu",
            Y,
            17,
        )
        if buyer or seller:
            man(
                move(426, 269) if seller else move(42, 209),
                206,
                k % 3,
                R if seller else G,
            )
            if k >= 6:
                cx = 339 if seller else 131
                oval(cx, 107, 36, ink, G if buyer else R)
                txt(cx, 107, "+1" if buyer else "−1", 29, G if buyer else R)
        else:
            panel(34, 111 - j, 158, 68)
            txt(113, 145 - j, fmt(a["ask_px"]), 26, Y, True)
    elif s == "P19a":
        title("Dữ liệu sổ lệnh lịch sử")
        panel(28, 83, 126, 133)
        for y in range(91, 203, 30):
            box(36, y, 109, 26, teal, sky)
            box(68, y + 7, 40, 9, cream, S)
        box(328, 89, 119, 108, stone, ink)
        panel(338, 99, 98, 88)
        for i in range(7):
            box(349, 110 + i * 10, rng.randint(26, 76), 3, G)
        for x in range(150, 350, 12):
            oval(x, 178, 6, M, B)
        for i in range(3):
            x = 151 + i * 59 + 5 * k
            oval(x, 151, 21, cream, B)
            oval(x, 151, 9, navy)
            for m in range(3):
                oval(
                    x + int(14 * cos(angle + m * 2)),
                    151 + int(14 * sin(angle + m * 2)),
                    3,
                    S,
                )
    elif s == "P19b":
        title("Giá giữa")
        line([(47, 139), (431, 139)], cream, 4)
        for x, z in [
            (75, fmt(a["bid_px"])),
            (240, fmt(q["mid"], 3)),
            (405, fmt(a["ask_px"])),
        ]:
            oval(x, 139, 10 + j if x == 240 else 7, O if x == 240 else G, ink)
            txt(x, 103 if x == 240 else 175, z, 22, Y if x == 240 else W, True)
    elif s in ("P19c", "P26b"):
        title("Bậc giá và dự báo" if s == "P19c" else "Tác động của mỗi lệnh mua")
        for x, steps, w in (
            [(33, [26] * 4, 43), (268, [10] * 4, 43)]
            if s == "P19c"
            else [(34, [37, 27, 20, 14, 10, 7, 4], 59)]
        ):
            y = 203
            for i, h in enumerate(steps):
                if i > int(u * len(steps)):
                    break
                y -= h
                box(x, y, w, 205 - y, teal, ink)
                box(x, y, w, 3, G)
                if s == "P26b":
                    txt(x + w // 2, y - 13, "+1", 12, Y)
                x += w
            if s == "P19c":
                line(
                    [(x - 40, y - 4), (x - 10, y - 22)],
                    sun if h > 10 else M,
                    5 if h > 10 else 2,
                )
                poly(
                    [(x - 8, y - 26), (x - 21, y - 24), (x - 10, y - 14)],
                    sun if h > 10 else M,
                )
        note("Minh họa định tính")
    elif s == "P20a":
        backdrop("S07")
        box(0, 146, 480, 89, navy)
        for i, x in enumerate([145, 341]):
            draw.ellipse((x - 75, 159, x + 75, 203), B, cream, 3)
            for z in range(x - 58, x + 55, 19):
                poly([(z, 191), (z + 9, 151 + j), (z + 18, 191)], M)
            capsule(x, 113, 170, ["Lệnh bị hủy", "Chênh giá"][i], Y, 16)
    elif s == "P20b":
        title("Lệnh chờ có thể biến mất")
        for i in range(9):
            if i >= 9 - k:
                x = 51 + i * 47
                box(x - 18, 100, 37, 68, navy, teal)
                line([(x-9,122),(x+9,141)], R, 3)
                line([(x+9,122),(x-9,141)], R, 3)
                continue
            man(51 + i * 47, 165, k % 2, G)
        txt(240, 198, f"{a['bid_q']} → 0", 24, sun)
    elif s == "P20c":
        for i, (z, c) in enumerate(
            [(fmt(q["mid"], 3) + "  ×", R), (fmt(a["ask_px"]) + "  ✓", G)]
        ):
            panel(32, 77 + 67 * i, 216, 58)
            txt(140, 106 + i * 67, z, 23, c)
        box(306, 72, 111, 68, S, cream)
        box(364, 90, 60, 25, brick, ink)
        oval(377, 102, 5, Y)
        coin(351, move(134, 194))
        note("Mất nửa bậc giá")
    elif s == "P21a":
        backdrop("S07")
        dial(240, 128, 71, angle)
        note("Nếu lệnh mua kéo dài cả ngày?")
    elif s == "P22a":
        box(29, 156, 190, 30, stone, ink)
        box(41, 113 + min(k, 4) * 3, 165, 47, G, B)
        txt(123, 137 + min(k, 4) * 3, "MUA 10.000.000", 15, ink)
        for i in range(5):
            y = 190 - i * 30
            box(243 + i * 27, y, 82, 25, R if k >= 4 + i else teal, B)
            txt(
                284 + i * 27,
                y + 12,
                fmt(a["ask_px"] + q["spread_tick"] * i),
                13,
                ink if k >= 4 + i else W,
                True,
            )
        title("Quét các mức giá chào")
    elif s == "P23a":
        cal(137, 103, "Ngày", k % 4 / 4)
        dial(334, 101, 48, angle)
        box(0, 204, 480, 30, teal)
        for i in range(7):
            x = i * 65 + 5 * k
            for dx in (0, 27):
                box(x + dx, 185, 10, 18 - (k + dx) % 3, M, ink)
            box(x, 165, 39, 27, M, B)
            oval(x + 34, 171, 15, M, ink)
            oval(x + 23, 174, 12, teal, ink)
            oval(x + 41, 167, 2, B)
            line([(x + 46, 173), (x + 46, 190), (x + 55, 185 + j)], M, 6)
    elif s == "P24a":
        desk()
        draw.arc((123, 65, 274, 209), 80, 300, ink, 17)
        line([(211, 122 + j), (279, 63 + j)], navy, 28)
        line([(216, 120 + j), (273, 69 + j)], sky, 12)
        line([(264, 51 + j), (289, 81 + j)], ink, 9)
        box(118, 195, 180, 13, navy, ink)
        box(141, 159, 146, 8, ink)
        box(186, 154, 73, 5, G)
        line([(245, 153), (365, 125)], teal, 3)
        oval(365, 124, 57, ink, cream)
        txt(365, 124, "Giao dịch", 15, G, False, 103)
    elif s == "P25a":
        desk()
        panel(84, 57, 312, 133)
        txt(240, 83, "Lillo & Farmer · 2003", 18, Y)
        for i in range(15):
            box(
                117 + i * 17, 107, 9, round(38 + 18 * sin(i + angle)), G if i % 4 else R
            )
        man(68, 196, k % 2, navy)
        man(393, 197, k % 2, teal)
        note("Minh họa định tính")
    elif s == "P25b":
        title("Vẫn hơi dễ là lệnh mua hơn")
        n = round(180 * u)
        draw.arc((47, 91, 433, 202), 180, 180 + n, Y, 4)
        for i in range(11):
            if i > int(u * 10):
                break
            txt(50 + 38 * i, 155, "+1", 17, G)
        txt(74, 186, "Hiện tại", 13)
        txt(396, 186, "Lệnh thứ 100", 13)
        note("Minh họa định tính")
    elif s == "P26a":
        backdrop("S07")
        box(0, 155, 480, 80, navy)
        coin(240, 178)
        spark(240, 178, 16 + j)
        for i in range(6):
            x = 240 + (1 if i % 2 else -1) * (move(142, 30) + i // 2 * 41)
            y = 143 + i // 2 * 17
            box(x - 16, y - 17, 32, 24, M, B)
            box(x - 13, y - 12, 26, 9, ink)
            for z in [-8, 5]:
                box(x + z, y - 10, 4, 5, Y)
                box(x + z, y + 23, 7, 13 - (k + z) % 5, ink)
            box(x - 11, y + 7, 22, 19, teal, B)
            box(x - 2, y - 25, 4, 8, ink)
            oval(x, y - 25, 4, R)
    elif s == "P27a":
        title("Đúng hướng, có lời?")
        for i in range(6):
            box(55 + i * 26, 183 - i * 15, 21, 22 + i * 15, G)
        arrow(242, 138, Y)
        sack(339, 141)
        txt(397, 140, "?", 38 + j, Y)
        note("Minh họa định tính")
    elif s == "P28a":
        for i, c in enumerate([G, O]):
            points = [
                (x, round(85 + 81 * i + 13 * sin(x / 37) + 8 * cos(x / 16 + i)))
                for x in range(66, 440)
            ]
            txt(38, 91 + i * 81, "AB"[i], 20, c)
            line(points, c, 4)
            scope(*points[90 + i * 133 + 8 * j], 31)
        note("Minh họa định tính")
    elif s == "P29b":
        backdrop("S16")
        for x, y, r in [(29, 185, 8), (55, 166, 13), (89, 152, 17)]:
            oval(x, y + j, r, cream, ink)
        draw.ellipse((69, 58 + j, 456, 183 + j), cream, ink, 3)
        txt(262, 100 + j, "Tương quan cao", 21, ink)
        txt(262, 138 + j, "= đi cùng nhau?", 21, ink)
    elif s == "P29a":
        title("Tương quan • Lợi suất từng ngày")
        box(44, 136, 392, 2, M)
        for i, h in enumerate([42, -35, 27, 49, -30, -46, 23, 38]):
            for b, c in enumerate([G, sun]):
                v = h + b * round(9 * sin(i + angle))
                box(54 + 48 * i + 18 * b, 136 - max(v, 0), 16, abs(v), c)
        note("Minh họa định tính")
    elif s == "P30a":
        backdrop("S16")
        y = round(110 + 32 * (1 - cos(angle)))
        path = [
            (x, round(110 + (y - 110) * sin((x - 68) * pi / 320)))
            for x in range(68, 389)
        ]
        line(path, ink, 9)
        line(path, O, 5)
        oval(50, 110, 23, L, S)
        oval(62, 95, 11, L, S)
        oval(420, 115, 40, S, ink)
        oval(393, 115, 23, stone, ink)
        oval(438, 109, 5, B)
        box(380, 141, 78, 12, brick, ink)
        line([(365, 83), (290 + j, 83)], ink, 6)
        poly([(272 + j, 83), (296 + j, 70), (296 + j, 96)], ink)
        note("Lực kéo về")
    elif s == "P31a":
        title("S = A − β·B")
        box(50, 96, 380, 26, sun, S)
        for x in range(54, 430, 8):
            box(x, 97, 2, 15 if (x - 54) % 40 == 0 else 8, ink)
        for y, c in [(137, G), (142, W)]:
            box(54, y, 375, 3, c)
        x = move(63, 276)
        box(x - 7, 86, 15, 71, O, B)
        oval(x, 151, 11, cream, ink)
        txt(240, 193, f"β = {a['beta']:g}" if k >= 8 else "β", 22, Y)
    elif s == "P33a":
        for i, z in enumerate("AB"):
            x = 112 + i * 240
            y = move(119, 84) if not i else move(199, 134)
            box(x - 50, 42, 100, 193, teal, cream)
            for w in [-35, 35]:
                box(x + w, 44, 4, 190, navy)
            box(x - 37, y - 28, 74, 56, cream, B)
            box(x, y - 26, 2, 52, S)
            oval(x, y, 19, ink)
            txt(x, y, z, 20, G)
        line(
            [
                (166, move(119, 84)),
                (186, move(119, 84)),
                (186, move(199, 134)),
                (166, move(199, 134)),
            ],
            sun,
            4,
        )
        txt(248, move(159, 109), f"{q['spread_open']:g} → {q['spread_close']:g}", 19, Y, True, 106)
    elif s == "P33b":
        title("Trước chi phí")
        for i, key in enumerate(["pnl_short_a", "pnl_long_b", "pnl_pair"]):
            if i * 3 <= k:
                x = 94 + i * 146
                panel(x - 62, 88, 124, 102)
                txt(x, 116, ["Bán A", "Mua B", "Tổng"][i], 15)
                txt(x, 155, f"{q[key]:+g} USD", 20, R if i == 0 else G, True)
    elif s == "P35a":
        desk()
        for i in range(7):
            x = 255 + (i % 3) * 4
            y = 186 - 18 * i
            box(x, y, 155, 18, [navy, brick, U][i % 3], B)
            box(x + 17, y + 3, 129, 11, cream, S)
        paper(63, 78 + j, 127, 118, Y)
        capsule(124, 128 + j, 148, "Ví dụ giản lược")
        capsule(332, 136, 207, "Phương pháp trong bài báo", Y)
    elif s == "P35b":
        title("Phần lệch so với nhân tố chung")
        pts = [(x, round(136 + 16 * sin(x / 47))) for x in range(38, 438)]
        line(pts, sky, 3)
        curve = [
            (x, round(y - 39 * exp(-(((x - 275) / 45) ** 2)) + 6 * sin(x / 11)))
            for x, y in pts
        ]
        line(curve[: 2 + round(398 * u)], sun, 3)
        if k >= 6:
            line([pts[237], curve[237]], R, 5)
        note("Minh họa định tính")
    elif s == "P36a":
        for i, z in enumerate(
            ["Hàng chờ nghiêng mua", "Dòng lệnh đang mua", "Cặp A–B lệch"]
        ):
            x = 240 - int(400 * max(0, 1 - (k - i * 2) / 7) ** 2)
            y = 75 + 60 * i
            panel(x - 171, y - 23, 342, 46)
            oval(x - 143, y, 9, [G, O, sky][i])
            txt(x + 14, y, z, 17, W, False, 284)
    elif s == "P36b":
        title("1 lý do × 3?")
        for x in [101, 240, 379]:
            frame(x - 43, 88, 86, 85)
            box(x - 43, 88, 86, 85, teal)
            line([(x - 41, 141), (x + 7, 90)], sky, 5)
            coin(x + j, 128)
            line([(x, 172), (240 + j, 208)], Y, 2)
        oval(240 + j, 208, 18, sun, S)
        coin(240 + j, 208)
    elif s == "P37a":
        box(17, 45, 446, 181, U, Y)
        for x in [23, 93, 389]:
            box(x, 51, 68, 167, E, cream)
        box(102, 53, 276, 165, E, sun)
        for i in range(3):
            x = 166 + i * 74
            y = move(75, 126) + round(14 * sin(angle + i) * sin(pi * u))
            box(x - 29, y - 28, 58, 58, cream, ink)
            for dx, dy in [(-15, -15), (15, 15), (0, 0), (-15, 15), (15, -15)][: 3 + i]:
                oval(x + dx, y + dy, 5, ink)
        capsule(240, 193, 240, "Thị trường chung", Y, 17)
    elif s == "P38a":
        for i, c in enumerate([G, O, sky]):
            x = 115 + i * 125
            for m in range(3):
                f = ((k + 4 * m) % 12) / 12
                oval(round(x + (240 - x) * f), 53 + int(f * 88), 7, c)
        poly(
            [(75, 104), (405, 104), (260, 162), (260, 181), (220, 181), (220, 162)],
            teal,
        )
        box(75, 103, 330, 6, cream)
        txt(240, 201, "α", 32, sun)
    elif s == "P38b":
        title("Ma trận tương quan")
        for i in range(5):
            for h in range(5):
                hot = {i, h} in ({1, 2}, {3, 4})
                c = (
                    R
                    if hot and k > 4
                    else cream if i == h else [navy, teal, sky][(i + h) % 3]
                )
                box(128 + 45 * i, 79 + 25 * h, 42, 23, c)
        note("Minh họa định tính")
    elif s == "P39a":
        poly([(180, 213), (300, 213), (240, 84)], teal)
        box(155, 209, 170, 8, Y)
        d = move(-5, 24)
        line([(88, 98 - d), (392, 98 + d)], Y, 6)
        oval(240, 98, 9, O, ink)
        for i, z in enumerate(["Lợi thế dự kiến", "Chi phí vào/ra"]):
            x = 88 + i * 304
            y = 98 + (-d if i == 0 else d)
            line([(x - 60, y + 60), (x, y), (x + 60, y + 60)], cream, 2)
            box(x - 64, y + 58, 128, 7, Y)
            for m in range(1 + 5 * i):
                coin(x + (m % 3 - 1) * 20 * i, y + 49 - 17 * (m // 3))
            capsule(x, y - 13, 151, z, W, 14)
    elif s == "P43b":
        desk()
        box(114, 58, 107, 24, Y, S)
        box(114, 73, 252, 125, Y, S)
        paper(128, 65, 224, 126, brick)
        box(114, 94, 252, 108, sun, S)
        txt(240, 118, "Medallion", 21, ink)
        txt(240, 163, "?", 37 + j, brick)
    elif s == "P43c":
        title("Giới hạn quy mô")
        for i in range(6):
            sack(54 + 47 * (i % 3), 138 + 49 * (i // 3))
        box(260, 80, 12, 140, stone, ink)
        for i in range(6):
            box(261, 87 + i * 21, 10, 10, brick)
        lock(266, 139 + j, Y)
        vault(378, 146, 51)
    elif s == "P43a":
        title("Thêm vốn, lợi thế mỏng đi")
        panel(160, 90, 163, 122)
        gear(223, 143, 45, angle / 5)
        gear(279, 174, 29, -angle / 5)
        for i in range(3):
            sack(44 + round((k + i * 4) % 12 * 9), 111 + i * 34)
        box(318, 128, 60, 24, teal, ink)
        for i in range(3 - int(2 * u)):
            coin(387 + i * 24, 155 + round(32 * u))
    elif s == "P46a":
        box(0, 36, 480, 199, navy)
        for x in range(4, 480, 21):
            box(x, 36, 4, 199, teal)
        title("Đại hội cổ đông Berkshire · 2020")
        man(240, 150, 0, ink)
        box(154, 143, 172, 87, S, ink)
        box(145, 140, 190, 10, L, ink)
        line([(190, 139), (190, 114), (216, 108)], B, 4)
        oval(216, 108, 6, M, B)
        for i in range(3):
            draw.arc(
                (207 - 7 * i, 99 - 7 * i, 225 + 7 * i, 117 + 7 * i),
                115,
                234 + j * 3,
                sun,
                2,
            )
        capsule(240, 187, 129, "Minh họa", cream, 15)
    elif s == "P46b":
        title("Ngành thay đổi sau đại dịch")
        poly(
            [
                (55, 80),
                (170, 94),
                (234, 85),
                (291, 110),
                (337, 99),
                (422, 75),
                (434, 93),
                (376, 135),
                (349, 167),
                (372, 202),
                (349, 199),
                (315, 172),
                (255, 183),
                (229, 209),
                (189, 179),
                (129, 172),
                (69, 138),
            ],
            teal,
        )
        for i, (x, y) in enumerate(
            [(86, 118), (153, 140), (214, 160), (287, 127), (345, 170)]
        ):
            pts = [
                (
                    round(x + (397 - x) * h / 100),
                    round(y + (108 - y) * h / 100 - 38 * sin(h * pi / 100)),
                )
                for h in range(101)
            ]
            line(pts, [W, sun, stone, navy, teal][min(4, (k + i) // 3)], 2)
            oval(x, y, 5, Y, ink)
        oval(397, 108, 6, O, B)
    elif s == "P46c":
        regional_view(rng)
        box(0, 152, 480, 83, navy)
        for x in range(0, 480, 38):
            box(x, 204, 21, 3, cream)
        for x in [92, 369]:
            box(x, 91, 10, 66, stone)
            box(x - 13, 85, 36, 18, ink)
            box(x - 10, 87, 30, 6, sky)
        x = move(69, 294)
        poly(
            [
                (x, 147),
                (x - 22, 97),
                (x, 97),
                (x + 29, 134),
                (x + 136, 134),
                (x + 161, 149),
                (x + 135, 160),
                (x + 12, 160),
            ],
            cream,
        )
        poly([(x + 75, 147), (x + 11, 184), (x + 39, 184), (x + 105, 147)], M)
        for m in range(10):
            box(x + 36 + 10 * m, 139, 6, 5, navy)
        note("Triển vọng ngành hàng không")
    elif s == "P47a":
        desk()
        paper(108, 46, 260, 174, brick)
        capsule(238, 83, 250, "Triển vọng doanh nghiệp", Y, 16)
        for i, z in enumerate(["Doanh thu", "Chi phí", "Dòng tiền"]):
            y = 118 + 34 * i
            box(132, y - 14, 212, 28, cream)
            txt(209, y, z, 14, ink)
            box(283, y - 8, 18, 18, cream, S)
            if k >= 3*i:
                line([(285,y),(292,y+6),(306,y-10)],U,4)
        scope(251 + 6*j, 153, 35)
    elif s == "P48a":
        desk()
        vault(180, 132, 73)
        for i in range(5):
            for m in range(3 + i):
                coin(267 + 27 * i, 192 - 10 * m)
        txt(357, 88, "?", 36 + j, ink)
    elif s in ("P49a", "P54a"):
        regional_view(rng)
        if s == "P49a":
            for x in [80, 240, 400]:
                line([(240, 61), (x, 61), (x, 148)], O if x == 240 else navy, 6)
                if x != 240:
                    oval(x, 147, 22, navy, cream)
            cover(240, 123)
            sack(240, 174 + j)
        else:
            cover(113, 116)
            for i, z in enumerate(["Đường sắt", "Năng lượng", "Sản xuất"]):
                y = 76 + i * 52
                line([(116, 175), (216, 175), (278, y), (318, y)], ink, 5)
                capsule(380, y, 133, z, Y, 14)
            sack(move(116, 296), 175 - round(47 * max(0, (u - 0.55) / 0.45)))
            note("Cung cấp vốn")
    elif s == "P53a":
        paper(45, 51, 264, 165, brick)
        box(55, 69, 244, 61, cream)
        txt(177, 84, "Phải trả lại", 18, ink)
        txt(177, 110, "người được bảo hiểm", 17, ink)
        chest(391, 149)
        lock(172, 167, Y)
        for i in range(3):
            coin(move(386, 224)+i*19, 169-round(63*sin(pi*u)))
    elif s == "P50a":
        desk()
        paper(87, 46, 306, 175, teal)
        box(96, 61, 286, 55, cream)
        txt(240, 81, "Bảo hiểm xe", 20, ink)
        box(135, 116, 68, 23, brick, ink)
        box(147, 103, 40, 17, sky, ink)
        for x in [149, 189]:
            oval(x, 140, 8, ink)
        txt(282, 104, "Hôm nay", 14, S)
        box(225, 152, 156, 56, cream)
        box(235, 192, 129, 2, stone)
        pts = [
            (240 + x, round(179 + 9 * sin(x / 5) - x / 12))
            for x in range(2 + round(105 * u))
        ]
        line(pts, navy, 3)
        x, y = pts[-1]
        line([(x, y), (x + 38, y - 42)], ink, 7)
        line([(x, y), (x + 37, y - 40)], O, 3)
    elif s == "P50b":
        desk()
        cal(126, 134, "Tháng" if k < 6 else "Năm", k % 4 / 4)
        for i in range(k + 1):
            coin(286 + i % 4 * 24, 146 - 20 * (i // 4))
        chest(322, 175)
    elif s == "P51b":
        title("Chi phí vốn có thể âm")
        box(316, 106, 122, 96, teal, cream)
        poly([(298, 107), (377, 76), (452, 107)], cream)
        for i in range(4):
            box(325 + i * 29, 115, 16, 79, cream)
        box(308, 194, 138, 10, stone)
        arrow(285, 150, G)
        sack(70, 151)
        for i in range(6):
            coin(107 + (i * 27 + k * 9) % 156, 151)
        note("Khi nghiệp vụ bảo hiểm có lãi")
    elif s == "P51c":
        title("Không phải năm nào cũng vậy")
        for i, z in enumerate(["Lãi", "Lỗ"]):
            x = 136 + 208 * i
            cal(x, 149, z, 0)
            if k >= i * 5:
                oval(x + 55, 181, 27, G if not i else R, B)
                txt(x + 55, 181, "✓" if not i else "×", 26, ink)
    elif s == "P52a":
        title("Điều kiện đi kèm")
        box(107, 91, 266, 119, S, cream)
        box(108, 101, 264, 12, L)
        txt(240, 139, "FLOAT", 27, Y, True)
        for i in range(22):
            x = 98 + 13 * i
            y = 116 + int((64 + j) * sin(i * pi / 21))
            draw.ellipse((x - 11, y - 8, x + 11, y + 8), outline=ink, width=6)
            draw.ellipse((x - 10, y - 7, x + 10, y + 7), outline=M, width=4)
        lock(240, 177 + j, Y)
    elif s == "P52b":
        desk()
        for i, z in enumerate(["Tiền mặt", "Trái phiếu kho bạc ngắn hạn"]):
            y = 62 + 82 * i
            h = round(29 * min(1, max(0, (k - i * 5) / 6)))
            box(69, y, 342, 75, ink, cream)
            for x in range(85, 389, 45):
                box(x, y + 3, 39, 36, G if i == 0 else cream, S)
                oval(x + 20, y + 14, 7, teal)
            box(74, y + h + 2, 332, 43, navy, sky)
            txt(240, y + h + 23, z, 16)
    elif s == "P53b":
        for i, z in enumerate(
            ["Công ty con gửi về", "Dự phòng nghĩa vụ", "Chưa có thương vụ đủ lớn"]
        ):
            x = 84 + i * 156
            capsule(x, 63, 154, z, Y, 13)
            box(x - 16, 81, 32, 36, teal, sky)
            box(x - 22, 108, 44, 12, M, B)
            coin(x, 130 + (k * 5 + i * 12) % 48)
        for i in range(21):
            for m in range(2 + int(5 * sin(i * pi / 20))):
                coin(40 + i * 20, 220 - m * 10)
    elif s == "P56b":
        box(0, 36, 480, 199, sky)
        cloud(185, 53, 2)
        cloud(403, 95, 1)
        box(0, 179, 480, 56, sea)
        for i in range(51):
            box(rng.randrange(465) + j, rng.randrange(185, 231), 12, 2, cream)
        for x, r, z in [
            (96, 1, "Quỹ nhỏ có chủ ý"),
            (328, 3, "Tập đoàn hàng trăm tỷ đô"),
        ]:
            y = 180 + j // r
            poly(
                [
                    (x - 42 * r, y - 10 * r),
                    (x + 43 * r, y - 10 * r),
                    (x + 31 * r, y + 4 * r),
                    (x - 33 * r, y + 4 * r),
                ],
                ink,
            )
            box(x - 25 * r, y - 21 * r, 38 * r, 11 * r, cream, ink)
            box(x - 21 * r, y - 28 * r, 9 * r, 8 * r, brick, ink)
            for i in range(5):
                box(x + (i * 7 - 21) * r, y - 18 * r, 4 * r, 4 * r, navy)
            capsule(x, 80 if r == 3 else 116, 234 if r == 3 else 163, z, Y, 14)
    elif s == "P56c":
        desk()
        for i, z in enumerate(["Sau phí rất cao", "Giá trị cả tập đoàn"]):
            x = 126 + 228 * i
            y = 67 + (1 - i * 2) * j
            paper(x - 88, y, 176, 143, brick if i == 0 else teal)
            capsule(x, y + 53, 170, z, Y, 15)
            for m in range(33):
                box(x - 71 + 4 * m, y + 111, rng.randrange(1, 4), 21, ink)
    elif s == "P56d":
        dial(125, 126, 62, angle)
        cal(348, 121, "Năm", k % 6 / 6)
        txt(125, 213, "Vài ngày", 16, Y)
        txt(348, 213, "Vài chục năm", 16, G)
    else:
        raise ValueError(s)
    # Exterior backgrounds may paint beyond the stage.
    box(0, 0, 480, 36, ink)
    box(0, 34, 480, 2, O)
    box(0, 235, 480, 35, ink)
    box(0, 235, 480, 1, Y)

ids=sorted(set(sum(timeline['scenes'].values(),[]))|originals)
Wd,H,C=480,270,240
index=[]
sheet=Image.new('RGB',(1920,((len(ids)+3)//4)*318),ink)
def composite(im,action,k):
    # Separate stage and investigator so the sprite cannot cover equations.
    if code in ('S32','TH1'):return im
    image=im.copy()
    side=(code in alternates and code!='S15a') or code in ('S01b','S08','S14a','S23b')
    gutter=280
    left=0 if side else gutter
    image.paste(ink,(0,144,1920,940))
    stage=im.crop((0,144,1920,940))
    image.paste(stage.resize((1640,680),Image.Resampling.NEAREST),(left,202))
    pen=ImageDraw.Draw(image)
    right=1640 if side else 0
    for j in range(3):
        pen.rectangle((right+12,214+192*j,right+266,394+192*j),navy,teal,4)
        for i in range(11):
            h=round(35+20*sin(i*.71+j+k*.24))
            pen.rectangle((right+24+21*i,379+192*j-2*h,right+36+21*i,379+192*j),teal)
    pen.rectangle((right,814,right+279,938),S)
    pen.rectangle((right,814,right+279,828),L)
    for x in range(0,1920,44):
        pen.rectangle((x,908,x+27,911),teal)
    if action.startswith('walk'):action='walk_in_right' if side else 'walk_in_left'
    pose=poses[action,k%12]
    # Draw props only on a copy of the side sprite. Keep the single host in frame.
    if code in ('P09a','P24a','P35a','P43a','P13a','P22a'):
        pose=pose.copy()
        brush=ImageDraw.Draw(pose)
        if code=='P09a' and 2<=k<=10:
            for dx in (-15,15):
                for color,w in [('#55372d',19),('#f3ba99',10)]:
                    brush.line([(265,251),(265+dx,207)],color,w)
        if code=='P24a':
            for x in (119,169):
                brush.line([(x,221),(x,383)],W,17)
            brush.rectangle((98,287,143,311),W,ink,3)
            brush.line([(113,294),(113,269)],teal,6)
        if code=='P35a':
            y=277-k%4*2
            brush.rectangle((123,y,246,y+122),cream,S,5)
            brush.line([(132,y+96),(161,y+64),(182,y+77),(232,y+28)],teal,7)
        if code=='P43a' and 2<=k<=10:
            brush.polygon([(229,236),(315,236),(284,277),(260,277)],fill=O)
            brush.ellipse((218,263,325,355),sun,ink,5)
            brush.text((272,309),'$',fill=S,font=font(1,60),anchor='mm')
        if code=='P13a':
            brush.line([(207,275),(263,179)],ink,20)
            brush.ellipse((206,94,324,212),outline=cream,width=10)
        if code=='P22a' and 2<=k<=10:
            y=269+min(4,k)*4
            brush.rectangle((225,y,344,y+32),G,ink,5)
            brush.rectangle((215,y+32,354,y+51),stone,ink,4)
    if side and not action.startswith('walk'):
        pose=pose.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        if action=='think':
            pose.paste(pose.crop((42,15,130,128)).transpose(Image.Transpose.FLIP_LEFT_RIGHT),(42,15))
    height=385 if code in timeline['math_scenes'] else 560
    if action=='point':height=min(height,460)
    pose=pose.resize((round(height*360/640),height),Image.Resampling.NEAREST)
    dx=(1 if side else -1)*int(205*(1-phase)) if action.startswith('walk') else 0
    if code=='S14a':
        coat=ImageDraw.Draw(pose)
        coat.line([(int(pose.width*.33),int(height*.36)),(int(pose.width*.31),int(height*.54))],W,9)
    if code=='S15a':
        pose=pose.rotate(-round(69*max(0,(k-6)/5)),expand=True)
        # After the stumble, anchor the visible silhouette to the floor.
        pose=pose.crop(pose.getbbox())
        height=pose.height
        dx=-round(160*max(0,1-k/6))
    if code=='P20a':
        height+=round(42*abs(sin(k*pi/6)))
    x=right+140-pose.width//2+dx
    if code=='S15a' and k>=6:
        x=max(12,x)
    image.alpha_composite(pose,(x,841-height))
    return image

for j,code in enumerate(ids):
    s=alternates.get(code,code)
    tag='[NGHIÊN CỨU]' if code in research else '[LỊCH SỬ]' if code in history else '[GIẢ ĐỊNH]'
    sources=set()
    mode='fit' if code in fit else 'once' if code in once else 'loop'
    action=gestures.get(code,'point' if not code in alternates else 'talk')
    if action.startswith('walk'):mode='once'
    n=1 if code in ('S32','TH1') else 3 if code in ('S18','S23') else 12 if code not in alternates or code in redrawn else 8
    folder=out/'frames'/code
    if n>1:folder.mkdir(exist_ok=True,parents=True)
    # Older exports can contain more frames. The renderer enumerates all PNGs.
    if folder.exists():
        for old in folder.glob('[0-9][0-9][0-9].png'):
            if int(old.stem)>=n:old.unlink()
    for kframe in range(n):
        phase=kframe/(n-1) if n>1 else 1
        t=round(phase*(counts[s]-1)) if s in counts else round(11*phase)
        if s=='S08':t=11
        if s=='S23' and code!='S23':t=2
        if s=='S09' and code!='S09':t=2 if code=='S10a' else 0
        if s=='S21' and code!='S21':t=0 if code=='S21a' else 2
        if code=='S18':t=kframe
        if code=='S18c':t=2
        if code=='S23':t=kframe
        if code=='S23a':t=0
        if code=='S23c':t=1
        if code=='S24a':t=9
        if code=='S17a':phase=min(.72,phase)
        if code=='S17b':phase=1
        if code=='S11c':phase=1
        if code=='S21b':phase=1
        if code=='S28c':phase=1
        im=composite(render(s,t),action,kframe).convert('RGB')
        if code=='TH1':im=im.resize((1280,720),Image.Resampling.LANCZOS)
        if n>1:im.save(folder/f'{kframe:03}.png',compress_level=1)
    im.save(out/(code+'.png'),compress_level=2)
    row=dict(code=code,scene=code,size=im.size,frames=n,fps=30,anim_fps=12,mode=mode,
             gesture=action if n>1 else None,tag=tag,sources=['assets/real/'+p for p in sorted(sources)],layers=[])
    if sources:row.update(license='chưa xác nhận',source_record='assets/real/SOURCES.md')
    index.append(row)
    x=j%4*480;y=j//4*318
    sheet.paste(im.resize((480,270),Image.Resampling.NEAREST),(x,y+35))
    ImageDraw.Draw(sheet).text((x+8,y+3),code,O,font(1,20))
    print(code,flush=True)
sheet.save(out/'contact-sheet.png')
(out/'art-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2))
