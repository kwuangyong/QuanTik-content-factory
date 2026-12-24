from emh_agents import *
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from html import escape
from base64 import b64encode
from concurrent.futures import ThreadPoolExecutor
import textwrap
a=out/'assets/cards';a.mkdir(exist_ok=True)
v=json.loads((out/'values.json').read_text())
fonts=[TTFont(p) for p in [brand/'assets/fonts/BeVietnamPro-Bold.ttf',brand/'assets/fonts/IBMPlexMono-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']]
def rect(x,y,w,h,c,b='none',r=0,sw=3):
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{b}" stroke-width="{sw}"/>')
def text(x,y,s,n=50,c=white,w=1500,mono=False,center=False):
    chars=[]
    for char in s:
        for i in [int(mono),2,0]:
            ft=fonts[i];k=ft.getBestCmap().get(ord(char))
            if k:break
        assert k,char
        name=f'f{i}-{ord(char)}'
        if name not in paths:
            gs=ft.getGlyphSet();pen=SVGPathPen(gs);gs[k].draw(pen)
            paths[name]=pen.getCommands()
        u=ft['head'].unitsPerEm
        chars.append((name,u,ft['hmtx'][k][0]/u))
    size=min(n,w/sum(t[2] for t in chars))
    assert size>=32,(s,size)
    if center:x-=size*sum(t[2] for t in chars)/2
    assert x>=108 and y-size>=55 and y+size*.28<=960,(x,y,s)
    g.append(f'<g fill="{c}" aria-label="{escape(s)}">')
    for name,u,step in chars:
        g.append(f'<use xlink:href="#{name}" transform="translate({x:.3f} {y}) scale({size/u} {-size/u})"/>')
        x+=step*size
    assert x<=1812,(x,s)
    g.append('</g>')
def logo(x,y,s):
    enc=b64encode((brand/'assets/logo.jpg').read_bytes()).decode()
    g.append(f'<image x="{x}" y="{y}" width="{s}" height="{s}" xlink:href="data:image/jpeg;base64,{enc}"/>')
def badge():
    rect(1390,81,405,78,panel,mint,20)
    text(1592,132,'Dữ liệu mô phỏng',36,mint,380,center=True)
def start(title='',sim=False,blank=False):
    global g,paths
    g=[];paths={}
    if blank:return
    rect(0,0,1920,1080,bg)
    for x in range(0,1920,60):rect(x,0,1,1080,'#102019');rect(0,x,1920,1,'#102019')
    logo(125,80,82)
    text(239,142,title,54,white,1110)
    if sim:badge()
def save(k):
    defs=''.join(f'<path id="{i}" d="{s}"/>' for i,s in paths.items())
    (a/(k+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1920" height="1080"><defs>'+defs+'</defs>'+''.join(g)+'</svg>')
start(blank=True);badge();save('badge')
titles=[
('Chợ cá lúc bình minh','Nếu ai cũng giỏi, ai sẽ trả tiền ra khơi?'),
('Giá cho ta biết gì?','Giả thuyết thị trường hiệu quả  /  EMH'),
('Ai trả tiền tìm tin?','Nghịch lý Grossman – Stiglitz'),
('Một phiên chợ bằng Python','Mỗi người buôn tự chọn cách tìm tin.'),
('Khi cả chợ đổi ý','Giá sẽ bám sát giá trị đến đâu?'),
('Chỗ ẩn dụ gãy','Một tấm lưới có thể mở ra. Giá trị thật thì sao?'),
('Thử đổi luật chơi','Nếu chi phí tìm tin tăng, ai còn ra khơi?'),
('Khi chợ tan','Sự thông minh có đủ để giá phản ánh mọi tin?')]
for i,(h,s) in enumerate(titles):
    start('QuanTik    /    Thị trường hiệu quả',i in (3,4))
    text(130,385,'CHƯƠNG   '+v['chapters'][i],52,orange,700,True)
    text(125,574,h,112,white,1650)
    text(130,702,s,53,sub,1620)
    for j in range(8):rect(130+207*j,878,184,14,orange if j==i else mint if j<i else edge)
    save('chapter-'+v['chapters'][i])
start('Chợ cá  ↔  Mô hình')
for i,(l,r) in enumerate([('Mẻ cá còn trong lưới','Giá trị ẩn θ'),('Bảng giá tại bến','Giá quan sát được P'),('Người ra khơi','Người có tin riêng, chiếm tỷ lệ λ'),('Người nhìn bảng','Người dùng thông tin từ giá'),('Khách vãng lai','Nhu cầu bất chợt gây nhiễu ε'),('Đồng xu trả cho chuyến đi','Chi phí tìm tin c')]):
    y=221+i*120
    rect(125,y,1670,110,panel,edge,12)
    text(170,y+72,l,46,white,690);text(902,y+72,'↔',52,orange)
    text(1010,y+72,r,44,mint,748)
save('mapping')
start('Từ giá đến hành vi')
for i,(name,desc) in enumerate([('Eugene Fama','Phân loại kiểm định theo thông tin có sẵn.'),('Grossman và Stiglitz','Ai chịu trả phí nếu giá tiết lộ hết tin?'),('Nhóm nghiên cứu Santa Fe','Mô phỏng thị trường với các tác nhân biết học.')]):
    y=337+224*i
    text(142,y,v['facts'][i][0],98,orange,395,True)
    text(575,y-10,name,58,white,1200);text(575,y+62,desc,43,sub,1200)
save('timeline')
start('EMH   /   Giá phản ánh tập thông tin nào?')
for i,(h,s) in enumerate([('Yếu','Lịch sử giá và khối lượng'),('Bán mạnh','Mọi thông tin công khai'),('Mạnh','Cả thông tin riêng')]):
    x=125+i*560;y=550-i*125
    rect(x,y,549,910-y,panel,edge,16);rect(x,y,549,10,[mint,gold,orange][i])
    text(x+36,y+116,h,63,[mint,gold,orange][i],485)
    for j,t in enumerate(textwrap.wrap(s,18)):text(x+36,y+205+j*60,t,44,white,480)
save('emh')
start('Nghịch lý Grossman – Stiglitz')
for x,y,h,s in [(125,255,'Nhiều người tìm tin','Giá phản ánh thêm tin.'),(1030,255,'Lợi thế thu hẹp','Ít người muốn trả phí.'),(1030,637,'Ít người tìm tin','Giá kém chính xác hơn.'),(125,637,'Tin riêng có giá trị','Lại có người chịu trả phí.')]:
    rect(x,y,755,249,panel,edge,20)
    text(x+45,y+103,h,56,orange,665);text(x+45,y+182,s,44,white,665)
for x,y,c in [(956,400,'→'),(1405,596,'↓'),(958,790,'←'),(500,596,'↑')]:text(x,y,c,70,mint,115,center=True)
save('loop')
start('Tính tay   /   Một lượt tìm tin',True)
rect(125,224,1670,690,white,edge,20)
b,l,gain,net=v['example']
for i,s in enumerate([f'Tỷ lệ đi biển λ = {pct(l)}     •     Phí c = {fmt(v["c"])} xu',f'Lợi thế = {fmt(b)} × ({fmt(v["x"][-1])} − {pct(l)}) = {fmt(gain)} xu',f'Sau phí còn {fmt(gain)} − {fmt(v["c"])} = {fmt(net)} xu','Người được đổi lượt sẽ chọn đi biển.']):
    text(202,369+i*145,s,62,bg if i!=2 else '#ad461c',1520)
save('whiteboard')
def rows(k,title,items,sim=False):
    start(title,sim)
    for i,(h,s) in enumerate(items):
        y=241+227*i
        rect(125,y,1670,202,panel,red if k=='limits' else edge,18)
        text(175,y+84,h,53,red if k=='limits' else orange,1550)
        text(175,y+155,s,45,white,1550)
    save(k)
rows('rules','Sổ luật tác nhân',[(f'{v["N"]} người buôn','Ban đầu, tất cả chọn trả phí để biết giá trị thật.'),('So lợi thế với phí','Lợi thế là sai số tuyệt đối kỳ vọng tránh được.'),('Cập nhật ngẫu nhiên',f'Mỗi vòng chọn {v["code"][-2].split(", ")[-1].split(")")[0]} người. Lợi thế vượt phí thì đi biển, hòa thì giữ nguyên.')],True)
rows('limits','Chỗ ẩn dụ gãy',[('Mở lưới là biết mẻ cá','Giá trị tài sản còn phụ thuộc vào tương lai.'),('Đi biển là biết đúng θ','Nghiên cứu thực tế vẫn có thể cho tín hiệu sai.'),('Cả chợ trả cùng một mức phí','Ngoài đời, mỗi người có chi phí và nguồn tin riêng.')])
rows('summary','Khi chợ tan',[('Giá chứa thông tin','Hãy hỏi giá đã phản ánh những thông tin nào.'),('Tìm tin có chi phí','Càng nhiều người biết, lợi thế riêng có thể càng nhỏ.'),('Luật chơi quyết định kết quả','Thay phí hoặc độ nhiễu rồi kiểm tra lại điểm cân bằng.')])
start('Kiến thức định lượng')
logo(125,259,184)
text(360,335,'Thả tim và theo dõi QuanTik',80,orange,1410)
text(360,432,'để học một kiến thức quant mỗi ngày',64,white,1410)
disc=(brand/'compliance.md').read_text().split('## Câu miễn trừ')[1].split('```text')[1].split('```')[0].strip()
for i,s in enumerate(textwrap.wrap(disc,49)):text(134,615+i*80,s,48,white,1650)
save('end')
def png(p):
    sp.run(['inkscape',str(p),'--export-filename='+str(p.with_suffix('.png'))],check=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(png,a.glob('*.svg')))
