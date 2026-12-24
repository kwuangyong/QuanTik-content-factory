"""Central coast sprites, logical pixel coordinates."""
from PIL import Image,ImageDraw
import math,random
from pixel_host import PixelHost
ink='#172334'
cream='#ffedbf'
wood='#994c36'
sun='#ffc255'
skin='#eb9460'
sea='#166574'
def new(w,h):
    global im,d
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im)
def box(x,y,X,Y,c,b=None):d.rectangle((x,y,X,Y),c,b)
def poly(points,c,b=None):d.polygon(points,c,b)
def line(points,c,w=1):d.line(points,c,w)
def oval(points,c,b=None):d.ellipse(points,c,b)
def fish(x,y):
    poly([x-4,y,x-8,y-3,x-8,y+3],sea,ink)
    oval((x-5,y-3,x+6,y+2),'#77bfbc',ink)
    line([x-3,y+1,x+3,y+1],cream)
    box(x+3,y-1,x+3,y-1,ink)
def props(a,sheet):
    data={}
    def save(k):
        data[k]=im.copy();im.save(a/(k+'.png'))
    for j,(name,col,shadow) in enumerate([('scout',sun,'#d27831'),('reader','#a6b9ad','#607180'),('guest','#94dafa','#4789ae')]):
        new(40,52)
        for x in [10,21]:
            box(x,36,x+7,48,ink);box(x+1,39,x+4,46,'#384460')
            box(x,47,x+9,50,ink);line([x+2,48,x+6,48],wood)
        box(8,23,29,39,shadow,ink);box(11,24,27,36,col)
        box(19,24,20,38,shadow)
        box(5,24,12,35,col,ink);box(6,33,11,37,skin,ink)
        box(27,24,32,34,col,ink);box(28,33,32,37,skin,ink)
        box(9,9,29,22,ink);box(13,12,28,21,skin)
        box(16,12,28,19,'#ffbe7f');box(11,16,14,18,skin)
        for x in [19,26]:box(x,14,x+1,16,ink)
        line([22,19,25,19],wood)
        if j==1:
            poly([3,12,17,1,35,12],sun,ink);line([10,10,26,10],cream)
            line([12,14,18,22,27,22],wood)
        elif j==0:
            box(8,5,28,12,col,ink);box(12,3,25,5,col,ink);box(8,10,33,12,shadow,ink)
            line([13,23,18,29,25,23],ink)
            for x in [16,23]:
                box(x,27,x+6,33,ink);box(x+1,28,x+3,30,'#64758b');box(x+1,32,x+5,33,'#91edee',ink)
        else:
            box(9,5,26,11,ink);box(12,3,20,6,ink);box(9,9,29,11,col,ink)
            box(5,30,13,41,wood,ink);line([7,33,11,33],sun)
        save(name)
        box(12,14,31,15,ink)
        for x in [16,24]:
            box(x,12,x+7,18,ink);box(x+1,13,x+5,16,'#34718b')
            line([x+1,16,x+4,13],'white',2)
        save(name+'-genius')
    for j in [0,1]:
        new(91,58)
        line([49,4,49,40],ink,2);line([10,38,49,6,78,37],ink)
        poly([50,4,64,7,50,11],'#e94938')
        box(24,21,54,39,cream,ink);box(20,19,58,22,sea,ink)
        for x in [27,36,45]:box(x,25,x+6,32,'#438696',ink);line([x+1,28,x+3,26],cream)
        if j:
            for x in [61,75,68]:fish(x,32 if x==68 else 36)
        poly([1,33,19,37,67,37,89,30,79,49,67,54,15,54],sea,ink)
        line([4,35,20,39,67,39,87,32],'#ec5b40',3);line([10,44,68,45,83,40],cream,2)
        for x in [22,48]:oval((x,39,x+8,48),ink);oval((x+3,42,x+5,45),sea)
        save(['boat-empty','boat-catch'][j])
    new(32,32);oval((1,2,30,31),wood,ink);oval((1,0,30,28),sun,ink);oval((5,4,26,24),'#e99732',cream)
    d.arc((11,10,21,20),40,320,ink,3);save('fee-c')
    new(96,68)
    for x in (9,80):box(x,6,x+6,67,wood,ink)
    box(0,0,95,52,wood,ink);box(2,2,93,49,'#d98e4b',ink)
    for y in range(5,50,8):line([3,y,92,y],wood)
    box(7,7,88,43,ink,cream);fish(19,25);save('board')
    new(63,52)
    poly([30,4,57,29,52,44,31,50,7,43,4,31],sea,ink)
    for x,y in [(20,30),(38,25),(32,40),(45,36)]:fish(x,y)
    for x in range(7,56,7):
        line([30,6,x,38+int(10*math.sin(x/18))],sun)
    for y in range(15,43,6):d.arc((max(5,30-y),y-12,min(56,30+y),y+4),0,180,cream)
    box(24,4,36,7,wood,ink)
    save('net-hidden')
    oval((21,15,42,40),ink);oval((26,19,37,36),None,cream);line([27,27,36,27],cream,2);save('net-theta')
    for k in ['gull','wave','smoke']:
        new(128,32)
        for i,h in enumerate([3,8,14,8]):
            x=i*32
            if k=='gull':
                p=[x+3,h,x+9,h,x+16,12,x+22,h,x+28,h]
                line(p,ink,3);line(p,cream)
            if k=='wave':line([x+1+i*2,18,x+8+i*2,18,x+11+i*2,16,x+23+i*2,16],'#def6dd',2)
            if k=='smoke':
                for q in range(3):
                    y=25-(q*8+i*2)%24;l=x+6+(25-y)//2;oval((l,y,l+7,y+5),(255,235,203,80+y*4))
        save(k)
    host=PixelHost(sheet)
    for k in ['point','chalk','surprise','think']:
        new(60,108);s=host.frames['point' if k in ('point','chalk') else 'idle',False,3 if k=='surprise' else 0][0]
        im.alpha_composite(s,(6,10))
        if k=='chalk':
            box(42,35,46,46,ink);box(43,36,45,45,'white');box(40,44,44,46,'#f5bb91',wood)
        if k=='surprise':
            box(39,6,43,16,sun,ink);box(40,18,43,21,sun,ink)
        if k=='think':
            box(29,62,34,74,(0,0,0,0))
            line([30,58,36,49,27,38],ink,9);line([30,57,35,49,28,39],'#dfc8ad',6)
            oval((24,34,30,40),'#fac7a6',wood)
            for x,y,r in [(38,23,1),(42,18,2),(49,10,5)]:oval((x-r,y-r,x+r,y+r),cream,ink)
        save('host-'+k)
    return data
def world(eve,art):
    r=random.Random(72)
    new(512,270)
    colors=('#453b70 #85527a #ce606c #fc835d #ffb25c #fece85' if eve else '#479eb5 #79c1c6 #9ad5cf #ffdec0 #ffd39a #ffb578').split()
    for i,c in enumerate(colors):
        box(0,i*23,511,269,c)
        if i:
            for x in range(0,512,2):box(x,i*23-1,x,i*23-1,c)
    for j in range(23):
        x=r.randrange(500);y=r.randrange(12,100)
        for i in range(6):
            w=r.randrange(4,33);box(x-w,y+i*2,x+w,y+i*2+1,colors[-2] if i<4 else colors[-1])
    sx=320 if eve else 210
    for radius,c in [(39,colors[-1]),(32,sun),(27,cream)]:oval((sx-radius,96-radius,sx+radius,96+radius),c)
    for j,col in enumerate(['#926078' if eve else '#6b9fa2','#534568' if eve else '#386e7b']):
        for x in range(512):
            y=int(124+12*j-(abs(x-260)/240)**1.8*58+8*math.cos(x/24+j)+3*math.sin(x/7)+r.random()*2)
            box(x,y,x,149,col)
    sky=im
    new(512,270)
    box(0,133,511,269,'#57466a' if eve else '#3597a1')
    for i in range(1700):
        x,y=r.randrange(512),r.randrange(133,211)
        c=r.choice([colors[-1],cream,sun]) if abs(x-sx)<r.randrange(4,10+y-130) else r.choice((['#925270','#b06069','#433d61'] if eve else ['#227e90','#5eb5b4','#85cabe']))
        box(x,y,x+r.randrange(2,17),y,c)
    for x in list(range(0,142,19))+list(range(376,512,17)):
        y=r.randrange(100,122)
        box(x,y,x+18,137,r.choice([wood,'#dd9a65','#c37052']),ink)
        poly([x-4,y,x+8,y-10,x+21,y],ink)
        line([x-3,y-2,x+8,y-11,x+18,y-3],'#e67245',2)
        box(x+4,y+4,x+9,y+10,sun if eve else sea,ink)
        line([x,137,x+16,137],ink,2)
    for x,y in [(58,101),(109,103),(446,90)]:
        line([x,y+19,x-2,y-14],ink,3)
        for dx in [-20,-13,12,19]:
            for i in range(4):line([x-2,y-14,x+dx//2,y-23+i,x+dx,y-17+i*2],'#214450')
    for x,y in [(158,118),(344,111),(296,128)]:im.alpha_composite(art['boat-empty'].resize((45,29),0),(x,y))
    im.alpha_composite(art['boat-catch'],(85,136))
    mid=im
    new(512,270)
    for y in range(202,270,9):
        box(0,y,511,y+8,'#603647' if eve else '#a65038')
        line([0,y,511,y],'#e79658',2);line([0,y+8,511,y+8],ink)
        for x in range(r.randrange(70),512,77):
            line([x,y,x,y+8],ink);box(x+3,y+3,x+4,y+4,ink)
        for i in range(31):
            x=r.randrange(512);line([x,y+5,x+r.randrange(3,19),y+5],wood)
    for x in [29,188,330,466]:
        box(x,179,x+8,210,wood,ink);box(x-1,181,x+9,184,cream,ink)
    for x in [18,399]:
        for u in (x+6,x+89):box(u,108,u+4,226,wood,ink)
        for i in range(10):
            l=x+i*10;c=cream if i%2 else '#e45136'
            box(l,99,l+9,122,c);oval((l,117,l+9,127),c,ink)
        line([x,99,x+99,99],ink,3)
        for i in range(4):
            l=x+18+18*i;line([l,128,l,141+i%2*6],ink);fish(l,142+i%2*6)
        box(x,183,x+99,218,wood,ink);box(x-3,182,x+102,188,sun,ink)
        for i in range(5):fish(x+14+i*17,178)
        for u in (x+15,x+55):im.alpha_composite(art['net-hidden'].resize((40,33),0),(u,194))
    for x in (27,437):
        oval((x,232,x+63,261),wood,ink);oval((x,229,x+63,248),ink,sun)
        for j in range(6):fish(x+r.randrange(9,52),r.randrange(235,244))
    return sky,mid,im
