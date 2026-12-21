"""Render QuanTik's Simons–Buffett draft art. Run python pipeline/pixel_simons.py."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi,exp
from functools import lru_cache
from fontTools.ttLib import TTFont
from pixel_host import PixelHost
import json, random, tempfile, subprocess, sys, runpy, os, contextlib, io

root=Path(__file__).resolve().parents[1]
ep=root/'episodes/simons-buffett-longform'
out=root.parents[2]/'social-output'/ep.name/'art'
out.mkdir(parents=True,exist_ok=True)
assets=root/'brand/assets'
host=PixelHost(root/'episodes/02-testable-hypothesis/host-pixel-sprites.png')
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
    box(x+3,y+4,w,h,B);box(x,y,w,h,D,col);box(x+1,y+1,w-2,2,K)
    for i in (x+4,x+w-6):
        for j in (y+5,y+h-6):box(i,j,2,2,col)
def frame(x,y,w,h):
    box(x-6,y-6,w+12,h+12,S,B);box(x-4,y-4,w+8,h+8,K,Y);box(x-2,y-2,w+4,h+4,B)
def photo(name,x,y,w):
    p=Image.open(ep/'assets/real'/name).convert('RGB')
    h=round(w*p.height/p.width);frame(x,y,w,h)
    canvas.paste(p.resize((w,h),Image.Resampling.NEAREST),(x,y));sources.add(name)
def lock(x,y,c):
    oval(x,y-7,14,K,c);oval(x,y-7,10,B,c);box(x-12,y-9,25,11,K)
    box(x-18,y-1,37,29,c,B);box(x-15,y+2,31,2,W);box(x-15,y+23,31,3,S)
    oval(x,y+10,4,B);box(x-2,y+10,5,9,B)
def man(x,y,t=0,col=G,old=False):
    for j in [-1,1]:
        u=x+j*(4+t);line([(x+j*4,y-16),(u,y-3),(u+3,y-3)],B,6)
        box(u-2,y-4,8,3,M)
    box(x-9,y-34,19,20,col,B);box(x-6,y-33,3,17,K);box(x+6,y-29,6,11,L,B)
    box(x-9,y-49,19,17,L,B);box(x-10,y-52,19,7,W if old else B)
    box(x-10,y-48,5,11,M if old else B);box(x+4,y-43,2,3,B)
    if old:box(x-3,y-37,12,6,W)
def tree(x,y,h):
    box(x-4,y-h,8,h,S)
    for i in range(3):
        v=y-h-12+i*13;r=16+i*5
        poly([(x,v-15),(x-r,v+16),(x+r,v+16)],U if i==0 else E)
        poly([(x,v-15),(x,v+16),(x+r,v+16)],K)
def floor(y):
    box(0,y,Wd,H-y,K);box(0,y,Wd,3,U)
    for j in range(y+8,H,12):
        box(0,j,Wd,1,D)
        for x in range(j%79,Wd,79):box(x,j-11,1,11,D)
def board(x,y,w,h):
    frame(x,y,w,h);box(x,y,w,h,K)
    for i,s in enumerate(['Σ  x + y    α','P(x)   λ · t','a² + b² = c²','E(X)   σ   β']):
        txt(x+w/2,y+17+i*(h-30)/4,s,13,U,True,w-8)
def person(x,y,t,tilt=False):
    p=host.frames['idle',t==2,0][0]
    p=p.resize((round(108*p.width/p.height),108),Image.Resampling.NEAREST)
    if tilt:p=p.rotate(-6,expand=True)
    canvas.paste(p,(x-p.width//2,y-p.height),p)
def arrow(x,y,c=G):
    box(x-20,y-2,32,5,c);poly([(x+9,y-10),(x+21,y),(x+9,y+10)],c)
def coin(x,y):
    oval(x,y,8,O,B);oval(x,y-1,6,Y,S);box(x-1,y-5,3,9,S)
def chest(x,y):
    box(x-42,y-25,85,52,S,Y);box(x-39,y-22,79,46,B)
    for i in [-34,29]:box(x+i,y-26,6,54,Y)
    txt(x,y,'FLOAT',14,Y,True,55)
def fmt(v,k=2):return f'{v:.{k}f}'.replace('.',',').replace('-','−')
def title(s):txt(C,59,s,17,W,False,432)
def rows(items,t=3):
    for i,(s,c) in enumerate(items[:t]):
        y=87+i*48;panel(54,y,372,40);box(54,y,4,40,c);txt(C,y+19,s,16,c,True,350)
def layers(name):
    global canvas,draw,texts
    p=canvas.resize((Wd*4,H*4),Image.Resampling.NEAREST);overlay(p)
    p.save(out/f'{code}_{name}.png')
    pieces.append(p);canvas=Image.new('RGBA',(Wd,H));draw=ImageDraw.Draw(canvas);texts=[]
def scene(s,t):
    v=Wd==270
    if s in ('S01','TH1','S01b'):
        board(20,91 if v else 46,Wd-40,196 if v else 175)
        if s=='S01b':
            floor(218);man(196,214,0,M,True);box(184,151,25,19,W,B);box(184,170,25,12,M)
            box(182,181,29,32,U,B)
            line([(205,185),(226,173),(240+t*4,138+t%3*5)],L,7)
            line([(237+i*4,135+i%3*5) for i in range(t+1)],W,2)
            txt(333,188,'Minh họa',12,Y);return
        if s=='S01':layers('bg')
        photo('simons.jpg',42 if v else 40,117 if v else 76,180)
        if s=='TH1':
            box(232,54,222,161,K);lock(344,85,Y);txt(344,151,'66%/năm?',34,O,False,209);txt(344,190,'Medallion · trước phí',13);return
        layers('mid')
        x,y=(125,251) if v else (346,113)
        box(x-100,y-23,201,44,B);txt(x,y,'JIM SIMONS',26,O,True,194)
        panel(x-92,y+30,184,42);txt(x,y+44,'MEDALLION FUND',14,Y,True);txt(x,y+61,'Minh họa',8,M)
    elif s=='S02':
        title('Medallion   /   1988–2018')
        for i,(p,z) in enumerate([('~66%','trước phí'),('~39%','sau phí')][:t+1]):
            x=132+216*i;panel(x-98,83,196,117);txt(x,128,p,41,[O,G][i],True);txt(x,176,'/năm  '+z,14)
        txt(C,222,'Trung bình theo từng năm, không phải lãi kép · Zuckerman (2019)',10,M)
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
            txt(x,84 if not i else 206,('+' if z>0 else '')+fmt(z*100,0)+'%',13)
        line([(56,163),(230,95),(414,163)],Y,3)
        for x,y in [(56,163),(230,95),(414,163)]:oval(x,y,5,Y,B)
        txt(C,228,f"Trung bình cộng {q['arith_mean']:.0%} · tài sản cuối = ban đầu",13)
    elif s=='S04':
        title('Từ toán học đến Medallion');floor(203)
        for i,label in enumerate(['IDA','Stony Brook','Long Island']):
            x=70+i*110-t*2
            if i==2:tree(x+40,201,82);tree(x-37,200,65)
            box(x-40,131,81,66,E,M)
            if i==1:poly([(x-48,132),(x,104),(x+48,132)],Y)
            for j in range(4):
                box(x-34+j*19,141,11,46 if i==1 else 18,M if i==1 else G,B)
                if i==0:box(x-34+j*19,166,11,19,K,Y)
            txt(x,91,label,11,W,False,102)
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
            y=(116+i*82) if v else 75+i*54;c=Y if i<=t else E
            panel(19,y-25,Wd-(56 if v else 38),73 if v else 50,c)
            lock(49,y+8 if v else y-3,c);txt(85,y,i+1,13,c)
            if v:
                words=z.split();txt(160,y-3,' '.join(words[:3]),12,W,False,125);txt(160,y+16,' '.join(words[3:]),12,W,False,125)
            else:txt(268,y,z,16,W,False,325)
        if v:txt(125,340,'Giả thuyết minh họa,',10,M);txt(125,354,'không phải mô hình của Medallion',10,M)
        else:txt(C,229,'Giả thuyết minh họa, không phải mô hình của Medallion',11,M)
    elif s=='S07':
        title('Hai cây nến giống hệt nhau?');floor(214)
        for x in (106,374):box(x-2,90,5,109,G);box(x-21,110,43,64,G);box(x-18,112,3,60,W)
        person(239,210,t);txt(238,84,'?',20,Y)
        line([(249,150),(262,158),(259+t%3,126)],M,8);oval(259+t%3,126,5,L,B)
    elif s=='S08':
        floor(205)
        if t<6:
            r=14+t*t*9;box(236,48,8,174,G);box(240-r,76-2*t,2*r,112+t*9,G);return
        for j in range(2):
            x=42+j*275;w=164 if j==0 else 107
            box(x,92,w,98,K);box(x,96,6,106,S);box(x+w-5,96,6,106,S)
            for k in range(0,w,14):box(x+k,83,14,23 if k%28 else 27,Y if k%28 else [G,R][j])
            txt(x+w/2,62,fmt(a[['bid_px','ask_px'][j]]),18,[G,R][j],True)
        for i in range(a['bid_q']//a['ask_q']):
            x=35+i*25-(11-t)*9;man(x,200,i%2);box(x-10,174,21,12,Y,S)
        man(377,200,0,R);txt(145,224,f"{a['ask_q']} cổ phiếu / người",11)
    elif s=='S09':
        title('Sổ lệnh');b,h=a['bid_q'],a['ask_q']
        rows([(f"Mua {fmt(a['bid_px'])} × {b} | Bán {fmt(a['ask_px'])} × {h}",W),(f'I = ({b} − {h}) / ({b} + {h})',M),('I = '+fmt(q['qi'],1),G)],t+1)
    elif s=='S10':
        panel(49,67,382,135);txt(C,108,f"“{q['qi']:.0%} sẽ tăng”",26);line([(116,123),(362,92)],R,6)
        txt(C,168,'I ∈ [−1, 1] là chỉ số, chưa phải xác suất',14,Y)
    elif s=='S11':
        title('Gould & Bonart');line([(74,82),(74,200),(415,200)],M,2)
        line([(x,round(200-112/(1+exp(-(x-240)/29)))) for x in range(75,407)],G,4)
        for x,z in [(74,'−1'),(240,'0'),(408,'1')]:txt(x,212,z,11)
        txt(53,88,'P  1',12);txt(51,199,'0',11);txt(434,199,'I',12)
        txt(182,106,'a, b ước lượng từ dữ liệu',11,Y)
    elif s=='S12':
        for i,z in enumerate(['Ước lượng','Kiểm tra ngoài mẫu']):
            x=130+i*220;box(x-109,51,218,32,[E,K][i]);txt(x,66,z)
        for i in range(5):
            if i!=2 or t<3:man(61+i*34,175,0,G if i!=2 else [Y,E,K][t])
        arrow(338,150);txt(337,119,fmt(q['mid'],3)+' → '+fmt(a['ask_px']),14,Y,True)
        txt(128,205,'Lệnh hủy');txt(337,205,'Giá giữa khó khớp')
    elif s=='S13':
        title('Từ lệnh mẹ đến lệnh con')
        for i in range(19):box(14+i*24,176,22,11,S,L)
        for x in range(30,460,96):box(x,187,9,17,S)
        for i in range(7):txt(136+i*48,213,'−1' if i==3 else '+1',13,R if i==3 else G)
        def elephant(x,k):
            y=175-25*k
            for j in (3,20):box(x+j*k,y+14*k,6*k,(11-(t+j)%2)*k,M,B)
            box(x,y,27*k,18*k,M,B);box(x+19*k,y-3*k,14*k,17*k,M,B)
            box(x+16*k,y,9*k,12*k,U,B);box(x+28*k,y+2*k,2*k,2*k,B)
            line([(x+31*k,y+10*k),(x+31*k,y+19*k),(x+36*k,y+17*k)],M,4*k)
        elephant(12,3)
        for j in range(6):elephant(116+j*54+t*3,1)
    elif s=='S14':
        title('Lillo & Farmer');box(25,80,430,30,E);txt(C,94,'+1   +1   +1   −1   +1   +1   …',16,G,True)
        txt(146,153,'C(k) = Corr(εₜ, εₜ₊ₖ)',14,W,True)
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
        floor(195)
        for x in (24,223,453):tree(x,194,76)
        cut=s=='S19';x=69+t*4;y=148+t*(22 if cut else 4)
        man(x,194,t%3,O)
        path=[(x+9,171),((x+y)//2,179+int(10*sin(t*pi/4))),(y,174)]
        line(path if not cut or t<2 else path[:2],Y,2)
        if cut and t>=2:line([(y-32,189),(y,174)],Y,2)
        box(y-14,171,30,15,L,B);box(y+7,160,16,17,O,B);box(y+9,157,6,7,S);box(y+18,165,2,3,B)
        for j in (-1,1):box(y+j*(8+t%3),185,5,9,L)
        line([(y-12,174),(y-19,166+t%3)],O,3)
        if cut:
            title('Khi sợi dây đứt');txt(C,219,'Phân kỳ · Phí vay cổ phiếu · Phí giao dịch · Gọi ký quỹ',13,Y)
        else:
            man(294+t,194,t%3);man(345+t*9,194,t%3,R)
            for j,z in enumerate(['Đồng liên kết','Tương quan']):txt(122+227*j,72,z,16)
            box(239,48,2,173,E)
    elif s=='S17':
        title('S = A − B');mu,sd=a['mu'],a['sd'];rng=random.Random(102)
        for h in (-1,0,1):
            y=160-20*h;box(58,y,350,1,U if h else Y);txt(40,y,fmt(mu+h*sd,0),11)
        path=[(60+i*8,round(160-16*sin(i*.74)-rng.gauss(0,6))) for i in range(42)]
        path.append((404,int(160-(q['spread_open']-mu)*10)));line(path,G,3);oval(*path[-1],5,O)
        txt(361,85,f"{q['spread_open']:g} · z = {q['z_open']:g}",14,O,True)
        txt(C,220,f'Dữ liệu mô phỏng    /    μ = {mu:g}    σ = {sd:g}',12,M)
    elif s=='S18':
        title('Hai cổ phiếu cùng tăng')
        rows([(f"Bán khống A   {a['a0']:g} → {a['a1']:g}   = {q['pnl_short_a']:g}".replace('-','−'),R),(f"Mua B         {a['b0']:g} → {a['b1']:g}   = +{q['pnl_long_b']:g}",G),(f"Tổng +{q['pnl_pair']:g} (trước chi phí)",Y)],t+1)
    elif s=='S20':
        x,y=(126,117) if v else (173,85)
        panel(x-105,y-34,210,156)
        for i in range(3):
            u=x-67+i*67;line([(u,y),(u,y+36),(x,y+60)],U,4)
            oval(u,y,19,G if t!=i+1 else U,B);txt(u,y,i+1,14,B)
        box(x-29,y+56,58,31,B,M);line([(x,y+80),(x+10,y+62)],O,6);txt(x,y+102,'thị trường chung',13)
        person(126 if v else 366,351 if v else 210,t,True)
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
        title(f"{a['p']:.0%} là giả định")
        items=[(f"E = {fmt(a['p'])}×{a['win']:g} − {fmt(1-a['p'])}×{a['loss']:g} = {fmt(q['ev_gross'])}",Y)]
        for k,n in q.items():
            if k.startswith('ev_net'):items.append(('Chi phí '+fmt(float(k.split('_')[-1]))+' → '+('+' if n>0 else '')+fmt(n),G if n>0 else R))
        rows(items)
    elif s=='S24':
        title('Tác động thị trường')
        poly([(117,123),(364,123),(262,175),(262,196),(218,196),(218,175)],U)
        box(117,120,247,6,Y);box(218,192,44,5,Y)
        for j in range(4+t*3):coin(141+j%12*18,111-j//12*16)
        for j in range(3-t//4):coin(215+j*23,208+t*2)
    elif s in ('S25','S25b','S31'):
        floor(202)
        if s=='S31':
            board(22,65,186,125);oval(240,132,25,B,E);txt(240,130,'≠',32,O)
            txt(115,218,'Jim Simons',13);txt(365,218,'Warren Buffett',13)
        else:
            title('Omaha  /  Berkshire Hathaway')
            for i in range(11):box(38+i*12,109-i%4*7,10,69+i%4*7,[E,U,S,Y][i%4],B)
            box(30,179,152,6,S)
            man(234,201,0,M,True);box(198,180,74,33,W,B);box(234,181,1,31,M)
            for i in range(4):box(205,187+i*5,23,1,U)
            box(107,207,195,11,S,Y);box(150,184,17,23,R,W);txt(235,229,'Minh họa',10)
        if s!='S25b':photo('buffett.jpg',311,95,118)
    elif s=='S26':
        title('2020 · Berkshire Hathaway')
        box(32,165,119,39,S,Y);box(32,157,62,9,Y)
        for i in range(4):
            x=87+i*84+t*6;y=129-i%2*24-t*3
            poly([(x-28,y-11),(x-20,y-11),(x-12,y-3),(x+20,y-3),(x+29,y+3),(x-23,y+5)],M)
            poly([(x+9,y),(x-8,y+16),(x-17,y+16),(x-4,y)],W)
            for j in range(4):box(x+j*5,y,2,2,B)
        txt(C,223,'Bán toàn bộ cổ phần 4 hãng hàng không lớn của Mỹ',13)
    elif s=='S27':
        for i,(z,b) in enumerate([('Thị trường giảm','→ bán'),('Triển vọng doanh nghiệp đổi','→ đánh giá lại')]):
            x=129+i*222;panel(x-106,60,212,154);txt(x,101,['✕','✓'][i],36,[R,G][i])
            txt(x,148,z,14,W,False,200);txt(x,181,b,16,[R,G][i])
    elif s=='S28':
        floor(207)
        for x in range(20,480,56):tree(x,205,55+x%48)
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
        man(65,129);arrow(137,100);chest(222,99);arrow(299,100)
        oval(388,97,27,K,Y);line([(388,77),(388,97),(388+19*sin(t*pi/6),97-19*cos(t*pi/6))],W,3)
        txt(85,149,'Đóng phí hôm nay',12);txt(365,149,'Bồi thường nhiều năm sau',12)
        txt(C,188,'Phí thu − (Bồi thường + Chi phí) > 0 → chi phí float < 0',13,Y)
        txt(C,218,'Chỉ đúng trong năm bảo hiểm có lãi',11,M)
    elif s=='S30':
        for i in range(9):oval(46+i*21,75-i%3*7,19,E)
        for i in range(22):line([(32+i*9,99+i%4*4),(24+i*9,117+i%4*4)],U,2)
        box(91,140,76,46,L);poly([(71,144),(127,106),(187,144)],S);box(117,158,20,28,K)
        chest(348,148);line([(306,123),(380,90)],Y,6)
        for j in range(5):coin(227+j*25,106+int(17*cos(j)))
        txt(126,211,'Float = nghĩa vụ phải trả',13);txt(353,211,'Tiền mặt = nhiều nguồn',13)
    elif s=='S32':txt(C,126,'Lợi thế của bạn là gì?',28)

def render(s,t):
    global canvas,draw,texts,pieces
    canvas=Image.new('RGBA',(Wd,H),B);draw=ImageDraw.Draw(canvas);texts=[];pieces=[]
    if s!='S32':
        for y in range(0,H,5):
            for x in range(y%10,Wd,10):box(x,y,1,1,D)
    scene(s,t)
    if s!='S32':
        y=49 if Wd==270 else 11
        canvas.paste(logo,(18,y));txt(70,y+10,'QuanTik',11)
        txt(187 if Wd==270 else 401,y+10,tag,10,M,False,95 if Wd==270 else 125)
    for i,z in enumerate(disclaimer):
        txt(125 if Wd==270 else 240,(362 if Wd==270 else 244)+i*(6 if Wd==270 else 10),z,5 if Wd==270 else 8,M,False,218 if Wd==270 else 450)
    if pieces:
        layers('fg');return Image.alpha_composite(Image.alpha_composite(*pieces[:2]),pieces[2])
    im=canvas.resize((Wd*4,H*4),Image.Resampling.NEAREST);overlay(im)
    return im

logo=Image.open(assets/'logo.jpg').resize((21,21),Image.Resampling.NEAREST)
disclaimer=['Nội dung giáo dục về phương pháp định lượng, không phải khuyến nghị mua bán chứng khoán.',
            'Kết quả mô hình phụ thuộc giả định và dữ liệu; hiệu suất quá khứ không đảm bảo tương lai.']
counts={'S01b':8,'S02':2,'S03':6,'S04':10,'S06':3,'S07':8,'S08':12,'S09':3,'S12':6,'S13':8,'S16':8,'S18':3,'S19':6,'S20':5,'S21':3,'S24':10,'S26':8,'S29':12}
ids=['S01','S01b','S02','S03','S03b']+[f'S{i:02}' for i in range(4,33)]+['S25b','TH1','S01_9x16','S06_9x16','S20_9x16']
index=[]
sheet=Image.new('RGB',(1920,10*322),B)
for j,code in enumerate(ids):
    s=code.split('_')[0];Wd,H=(270,480) if '_' in code else (480,270);C=Wd//2
    tag='[LỊCH SỬ]' if s in 'S01 S01b S02 S03 S04 S05 S25 S25b S26 S27 S28 S29 S30 S31 S32 TH1'.split() else '[NGHIÊN CỨU]' if s in ['S11','S14','S15','S16'] else '[GIẢ ĐỊNH]'
    sources=set();n=counts.get(s,1)
    for t in range(n):
        im=render(s,t).convert('RGB')
        if code=='TH1':im=im.resize((1280,720),Image.Resampling.NEAREST)
        if n>1:
            folder=out/'frames'/code;folder.mkdir(exist_ok=True,parents=True)
            im.save(folder/f'{t:03}.png',compress_level=2)
    im.save(out/(code+'.png'))
    row=dict(code=code,scene=s,size=im.size,frames=n,fps=30,tag=tag,sources=['assets/real/'+p for p in sources],layers=[code+'_'+p+'.png' for p in ['bg','mid','fg']] if pieces else [])
    if sources:row.update(license='chưa xác nhận',source_record='assets/real/SOURCES.md')
    index.append(row)
    im.thumbnail((474,278));x=j%4*480;y=j//4*322
    sheet.paste(im,(x+(480-im.width)//2,y+33));ImageDraw.Draw(sheet).text((x+8,y+3),code,O,font(1,20))
sheet.save(out/'contact-sheet.png')
(out/'art-index.json').write_text(json.dumps(index,ensure_ascii=False,indent=2))
print(out,len(index))
