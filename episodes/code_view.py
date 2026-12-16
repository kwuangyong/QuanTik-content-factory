from emh_agents import *
v=json.loads((out/'values.json').read_text())
a=out/'assets'
def code():
    lines=v['code']
    cues=['Tất cả cùng tính tỷ lệ người đi biển.','Càng nhiều người đi biển, lợi thế tìm tin càng nhỏ.','Nếu lợi thế vừa bằng phí, mọi người giữ nguyên lựa chọn.','Mỗi vòng, một nhóm ngẫu nhiên được đổi cách làm.']
    srt=''
    for j,(start,end) in enumerate([(0,2),(2,3),(3,4),(4,6)]):
        im=canvas('Python   /   emh_agents.py')
        d=ImageDraw.Draw(im)
        for i,s in enumerate(lines):
            y=310+i*87
            if start<=i<end:
                d.rectangle((158,y-41,1762,y+41),'#243c2c')
                d.rectangle((158,y-41,167,y+41),orange)
            label(im,189,y,s,43,white if start<=i<end else sub,'lm',True)
        label(im,180,870,cues[j],42,mint)
        im.save(a/f'python-{j+1}.png')
        srt+=f'{j+1}\n00:00:{j*5:02},000 --> 00:00:{j*5+5:02},000\n{cues[j]}\n\n'
        for f in range(150):yield im
    (a/'python.srt').write_text(srt)
def board():
    base=canvas('Bảng giá tại chợ')
    place=Image.open(a/'sprites/board.png').resize((960,680),0)
    base.paste(place,(480,253),place)
    for f in range(240):
        im=base.copy()
        t=min(v['T'],round(f*v['T']/192))
        label(im,1040,505,fmt(round(v['P'][t],2)),128,gold,'mm',True)
        label(im,960,855,'Vòng '+str(v['rounds'][t]),44,white,'mm')
        yield im
movie(a/'board.mp4',board())
movie(a/'python.mp4',code())
