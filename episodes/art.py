from emh_agents import *
import sys
sys.path.insert(0,str(brand.parent/'pipeline'))
from pixel_fishmarket import props,world
a=out/'assets'
p=a/'sprites';p.mkdir(exist_ok=True)
art=props(p,next((brand.parent/'episodes').glob('02*/host*png')))
v=json.loads((out/'values.json').read_text())
def place(im,k,x,y,z):
    o=art[k];im.paste(o.resize((o.width*z,o.height*z),0),(x,y),o.resize((o.width*z,o.height*z),0))
def loop(layers):
    for f in range(180):
        b=Image.new('RGBA',(480,270))
        for j,layer in enumerate(layers):
            b.alpha_composite(layer,(-16+round((j+1)*4*math.sin(f*math.pi/90)),0))
            if j==1:
                for k,x,y in [('gull',226,21),('gull',275,39),('wave',177,150),('wave',311,161),('wave',210,167),('smoke',382,68),('smoke',90,64)]:
                    u=(f//6+x)%4*32
                    b.alpha_composite(art[k].crop((u,0,u+32,32)),(x+round((35 if k=='gull' else 5)*math.sin(f*math.pi/90)),y))
        yield b
for eve,name in enumerate(['dawn','dusk']):
    layers=world(eve,art)
    for i,l in enumerate(layers):l.resize((2048,1080),0).save(a/f'{name}-{i+1}.png')
    movie(a/f'{name}.mp4',loop(layers),480,270)
im=Image.new('RGB',(1920,1080),'#f4f6e9');d=ImageDraw.Draw(im)
for x in range(0,1920,60):d.line((x,0,x,1080),'#dfe9de');d.line((0,x,1920,x),'#dfe9de')
dark='#103a31'
im.paste(Image.open(brand/'assets/logo.jpg').resize((108,108)),(125,85))
label(im,267,139,'HỌC QUANT CÙNG QUANTIK',49,dark)
label(im,1790,139,'EMH',52,dark,'rm')
d.rounded_rectangle((118,219,800,555),48,orange)
label(im,455,375,str(v['N']),306,bg,'mm',True)
label(im,115,712,'THIÊN TÀI',167,dark)
for k,x,y,z in [('reader',905,322,6),('guest',1500,235,6),('scout',1155,213,8)]:
    place(im,k+'-genius',x,y,z)
d.polygon([(1050,700),(1280,700),(1280,648),(1390,727),(1280,806),(1280,754),(1050,754)],dark)
label(im,1540,723,'?',280,'#de561c','mm')
d.line((125,863,1795,863),dark,4)
label(im,125,912,'Dữ liệu mô phỏng • Không phải khuyến nghị',38,dark)
label(im,1790,912,'quantik.io.vn',41,dark,'rm')
im.save(out/'thumbnail.png')
sheet=Image.new('RGBA',(240,52))
for i,k in enumerate(list(art)[:6]):sheet.alpha_composite(art[k],(40*i,0))
sheet.save(p/'traders.png')
def market():
    for f,frame in enumerate(loop(world(False,art))):
        frame=frame.resize((1920,1080),0)
        for i,k in enumerate(['reader','scout','guest']):
            x=455+i*375;y=920
            ImageDraw.Draw(frame).ellipse((x+36,y-17,x+227,y+21),'#4a3033')
            place(frame,k+'-genius',x,y-312-(6 if (f+i*21)%90<24 else 0),6)
        place(frame,'host-think' if f<90 else 'host-point',164,398,5)
        frame.paste(Image.open(brand/'assets/logo.jpg').resize((80,80)),(123,80))
        d=ImageDraw.Draw(frame)
        d.rounded_rectangle((238,80,1780,314),24,bg,edge,4)
        label(frame,1000,153,'Nếu ai cũng đoán giỏi, ai còn trả phí ra khơi?',58,white,'mm')
        label(frame,985,249,'A    Cả chợ                         B    Chỉ một phần',51,gold,'mm')
        yield frame
movie(a/'opening.mp4',market())
