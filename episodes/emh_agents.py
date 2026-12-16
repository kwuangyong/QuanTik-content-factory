"""Run from repo root. Python 3.10+, pillow, ffmpeg. No observations from markets."""
from pathlib import Path
import subprocess as sp, random,json,math,inspect
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
root=Path(__file__).resolve().parents[1]
out=root/'social-output/emh-agents'
charts=out/'charts'
charts.mkdir(parents=True,exist_ok=True)
brand=root/'.claude/skills/quantik-video-factory/brand'
bg,panel,edge,white,sub,orange,mint,red,gold='#080d0b #0d1913 #294337 #edf4ef #a6b9ad #ff914d #67d6a5 #f08088 #e3c16c'.split()
def step(agents, scale, fee, rng):
    share = sum(agents) / len(agents)
    gain = scale * (1 - share)
    if abs(gain - fee) > 1e-9:
        for i in rng.sample(range(len(agents)), 5):
            agents[i] = gain > fee

def simulate():
    seed,N,T,c,B=1980,100,80,1.6,8
    rng=random.Random(seed)
    agents=[True]*N
    states=[]
    for t in range(T+1):
        states.append(list(map(int,agents)))
        step(agents,B/2,c,rng)
    lam=[sum(a)/N for a in states]
    xs=[i/N for i in range(N+1)]
    star=1-c/(B/2)
    theta=[100.]
    for i in range(T):theta.append(theta[-1]+rng.uniform(-1,1))
    shock=[max(0,1-abs(i-47)/12)*14 for i in range(T+1)]
    prices=[v+(1-l)*rng.uniform(-B,B)+s for v,l,s in zip(theta,lam,shock)]
    noises=[rng.uniform(-B,B) for _ in range(2000)]
    return dict(seed=seed,N=N,T=T,c=c,B=B,states=states,lam=lam,x=xs,star=star,
        advantage=[B/2*(1-x) for x in xs],cost=[c]*len(xs),
        error=[sum(abs((1-x)*e) for e in noises)/len(noises) for x in xs],
        theta=theta,P=prices,shock=shock,rounds=list(range(T+1)),sample=len(noises),
        ticks=[list(range(0,T+1,20)),xs[::25],list(range(6)),list(range(math.floor(min(prices+theta)/5)*5,math.ceil(max(prices+theta)/5)*5+1,5))],
        chapters=[f'{i:02}' for i in range(1,9)],example=[B/2,.5,B/4,B/4-c],
        facts=[['1970','doi:10.2307/2325486'],['1980','JSTOR 1805228'],['1990s','Arthur et al. 1997, Santa Fe artificial stock market']],
        code=inspect.getsource(step).splitlines())
@lru_cache(None)
def font(n,mono=False):
    return ImageFont.truetype(str(brand/'assets/fonts'/('IBMPlexMono-Bold.ttf' if mono else 'BeVietnamPro-Bold.ttf')),n)
def label(im,x,y,s,n=44,color=white,anchor='lm',mono=False):
    d=ImageDraw.Draw(im)
    ft=ImageFont.truetype("DejaVuSans-Bold.ttf",n) if any(i in s for i in "λθ") else font(n,mono)
    box=d.textbbox((x,y),s,font=ft,anchor=anchor)
    assert box[0]>=100 and box[1]>=60 and box[2]<=1820 and box[3]<=960,(s,box)
    d.text((x,y),s,color,ft,anchor=anchor)
def canvas(title):
    im=Image.new('RGB',(1920,1080),bg)
    d=ImageDraw.Draw(im)
    for i in range(0,1920,60):d.line((i,0,i,1080),'#102019');d.line((0,i,1920,i),'#102019')
    im.paste(Image.open(brand/'assets/logo.jpg').resize((80,80)),(124,80))
    label(im,234,120,title,55)
    d.rounded_rectangle((1390,81,1795,159),20,panel,mint,3)
    label(im,1592,119,'Dữ liệu mô phỏng',36,mint,'mm')
    d.rounded_rectangle((125,210,1795,950),26,panel,edge,3)
    return im
def movie(path,frames,w=1920,h=1080):
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-','-vf','scale=1920:1080:flags=neighbor','-c:v','libx264','-threads','3','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(path)]
    with sp.Popen(cmd,stdin=sp.PIPE) as p:
        for im in frames:p.stdin.write(im.convert('RGB').tobytes())
    assert p.returncode==0
def fmt(x):return f'{x:g}'.replace('.',',')
def pct(x):return f'{x:.0%}'
def chart(v,k):
    title=['Tỷ lệ người trả phí','Khi nào lợi thế vừa đủ bù phí?','Giá lệch bao xa?','Khi giá rời xa giá trị','Ai còn đi tìm tin?'][k]
    base=canvas(title)
    d=ImageDraw.Draw(base)
    if k==4:
        for j,(s,col) in enumerate([('Đi biển',gold),('Nhìn giá',sub)]):
            d.rectangle((1010,560+j*90,1050,600+j*90),col)
            label(base,1080,580+j*90,s)
        for f in range(240):
            t=min(v['T'],round(f*v['T']/192))
            im=base.copy()
            d=ImageDraw.Draw(im)
            for i,a in enumerate(v['states'][t]):
                x,y=225+66*(i%10),251+66*(i//10)
                d.rounded_rectangle((x,y,x+56,y+56),8,gold if a else sub)
                if a:d.rectangle((x+19,y+19,x+37,y+37),bg)
            label(im,1010,350,'Vòng '+str(v['rounds'][t]),48)
            label(im,1010,455,'λ = '+pct(v['lam'][t]),78,orange)
            label(im,1010,810,'Mỗi ô là một người buôn.',42,sub)
            yield im
        return
    timed=k in (0,3)
    xs=v['rounds' if timed else 'x']
    xt=v['ticks'][0 if timed else 1]
    yt=v['ticks'][[1,2,2,3][k]]
    X=lambda x:round(314+1350*x/xt[-1])
    Y=lambda y:round(788-427*(y-yt[0])/(yt[-1]-yt[0]))
    series=[[('lam','λ  ·  Đi biển',orange)],[('advantage','Lợi thế',orange),('cost','Chi phí',mint)],[('error','Trung bình |P − θ|',orange)],[('P','Giá P',orange),('theta','Giá trị θ',mint)]][k]
    for j,(_,s,col) in enumerate(series):
        x=200+385*j
        d.line((x,280,x+55,280),col,9)
        label(base,x+75,280,s,41,col)
    label(base,1720,280,['Tỷ lệ','Xu','Xu','Xu'][k],36,sub,'rm')
    for y in yt:
        d.line((314,Y(y),1664,Y(y)),edge,3)
        label(base,285,Y(y),pct(y) if k==0 else fmt(y),34,sub,'rm',True)
    for x in xt:label(base,X(x),836,fmt(x) if timed else pct(x),34,white,'mm',True)
    label(base,990,904,'Vòng' if timed else 'λ  ·  Tỷ lệ đi biển',38,sub,'mm')
    if k==3:label(base,1020,280,'Bong bóng giả lập',40,red)
    for f in range(240):
        im=base.copy()
        d=ImageDraw.Draw(im,'RGBA')
        end=min(len(xs)-1,round(f*(len(xs)-1)/192))
        if k==3:
            for i in range(end):
                if v['shock'][i]>0:d.rectangle((X(i),361,X(i+1),788),(240,128,136,65))
        for key,_,col in series:
            pts=[(X(x),Y(v[key][i])) for i,x in enumerate(xs[:end+1])]
            if end:d.line(pts,col,8,joint='curve')
            x,y=pts[-1];d.ellipse((x-10,y-10,x+10,y+10),col)
        if k==1 and xs[end]>=v['star']:
            x,y=X(v['star']),Y(v['c'])
            for j in range(365,786,24):d.line((x,j,x,j+12),gold,4)
            d.ellipse((x-14,y-14,x+14,y+14),gold,bg,4)
            label(im,x+30,430,'λ* = '+pct(v['star']),46,gold)
        yield im
if __name__=='__main__':
    path=out/'values.json'
    path.write_text(json.dumps(simulate(),ensure_ascii=False,indent=1))
    v=json.loads(path.read_text())
    for i in range(5):movie(charts/f'D{i+1}.mp4',chart(v,i))
