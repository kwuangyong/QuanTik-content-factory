"""Twelve-frame gestures derived from the original QuanTik sprite cells."""
import json
from math import sin,pi,cos
from PIL import Image,ImageDraw,ImageOps

ACTIONS="walk_in_left walk_in_right point surprise think write nod shrug talk".split()
def library(sheet,out):
    cells=[]
    for i in range(4):
        x=i%2*627;y=i//2*627
        a=sheet.crop((x,y,x+627,y+627)).convert("RGBA")
        cells.append(a.crop(a.getchannel('A').point(lambda v:255 if v>150 else 0).getbbox()))
    result={}
    index={}
    for j,action in enumerate(ACTIONS):
        strip=Image.new("RGBA",(360*12,640))
        for k in range(12):
            u=k*pi/6
            pulse=(1-cos(u))/2
            h=int(7*pulse)
            p=Image.new("RGBA",(360,640))
            walk=action.startswith("walk")
            idx=(0,2,2,2,0,0,0,3,3,3,0,0)[k] if walk else int(action=="point" and 2<=k<=10)
            cell=cells[idx]
            x=136-cell.width//2 if idx!=1 else 53
            y=632-cell.height-h
            if action=="surprise":
                x-=round(32*pulse);y-=round(16*pulse)
            if action=="shrug":y-=h
            if action=="nod":
                p.alpha_composite(cell.crop((0,165,cell.width,cell.height)),(x,y+165))
                p.alpha_composite(cell.crop((0,0,cell.width,165)),(x,y+int(pulse*15)))
            else:p.alpha_composite(cell,(x,y))
            d=ImageDraw.Draw(p)
            if action=="talk" and k%4<2:d.ellipse((x+105,y+137,x+124,y+146),'#55372d')
            if action in ('think','write','shrug'):
                hand=(x+110,y+162+h) if action=='think' else (x+197,y+260-4*h)
                for c,w in [('#55372d',42),('#ebd9be',32)]:
                    d.line([(x+145,y+224),(x+158,y+283),hand],c,w,joint='curve')
                hx,hy=hand
                d.ellipse((hx-14,hy-13,hx+14,hy+13),'#f3ba99','#55372d',4)
                if action=='write':
                    d.rectangle((x+98,y+280,x+198,y+365),'#fff0cd','#55372d',5)
                    for r in range(3):d.line((x+110,y+300+16*r,x+177,y+300+16*r),'#975637',3)
                    d.line((hx+15,hy-8,x+134+h*4,y+313),'#e58229',8)
            if action in ('surprise','think'):
                d.text((235,36-h),'!' if action=='surprise' else '?',font_size=82,fill='#ffb047',stroke_width=5,stroke_fill='#18344b')
            if action=='walk_in_right':p=ImageOps.mirror(p)
            result[action,k]=p
            strip.alpha_composite(p,(k*360,0))
        strip.save(out/(action+'.png'))
        index[action]=dict(file=action+'.png',cell=[360,640],frames=12,anim_fps=12)
    (out/'index.json').write_text(json.dumps(index,indent=2))
    return result
