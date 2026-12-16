from emh_agents import *
import hashlib,csv,sys,xml.etree.ElementTree as ET
sys.path.insert(0,str(brand.parent/'qa'))
from check_banned import check,disclaimer
v=json.loads((out/'values.json').read_text())
assert v==simulate() and all(len(r)==100 and sum(r)/100==l for r,l in zip(v['states'],v['lam']))
assert abs(v['advantage'][v['x'].index(v['star'])]-v['c'])<1e-9
cards=out/'assets/cards'
texts={s.stem:' '.join(i.get('aria-label') for i in ET.parse(s).iter() if i.get('aria-label')) for s in cards.glob('*.svg')}
assert disclaimer() in texts['end']
assert len(texts)==18
result=check(list(texts.values())+[(out/'assets/python.srt').read_text()]+[p.read_text() for p in (root/'episodes').glob('*.py') if p.name!='audit.py'])
assert not result['fail'],result
media=sorted(p for p in out.rglob('*') if p.suffix in ['.mp4','.png','.svg','.srt','.json'])
with (out/'Nguon-va-quyen.csv').open('w',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['Tệp','Kích thước / thời lượng','Nguồn tạo','Tư liệu kèm theo','Phạm vi sử dụng','SHA256'])
    for p in media:
        k=p.stem
        origin='episodes/emh_agents.py + values.json'
        src='QuanTik, logo.jpg • Be Vietnam Pro và IBM Plex Mono (OFL) • DejaVu Sans (DejaVu License)'
        if 'sprites' in p.parts or k.startswith(('dawn','dusk')):
            origin='pipeline/pixel_fishmarket.py + episodes/art.py'
            src='Pixel tự vẽ bằng mã'
            if k.startswith('host'):src='QuanTik, episodes/02-testable-hypothesis/host-pixel-sprites.png + pipeline/pixel_host.py • phái sinh'
        elif 'cards' in p.parts:origin='episodes/cards.py + values.json + Ho-so.md + brand/compliance.md'
        elif k in ('opening','thumbnail'):origin='episodes/art.py + sprites + values.json';src+=(' • mascot tập 02' if k=='opening' else '')
        elif k.startswith(('python','board')):origin='episodes/code_view.py + values.json'
        elif k.startswith('chapters'):origin='episodes/sequence.sh + cards + charts + python.mp4 + board.mp4'
        size=''
        if p.suffix=='.mp4':
            stream=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
            assert len(stream)==1
            t=stream[0]
            assert (t['width'],t['height'],t['r_frame_rate'],t['codec_name'])==(1920,1080,'30/1','h264')
            size='1920 × 1080 / '+t['duration']+' s'
            if k.startswith('D'):assert int(t['nb_frames'])==240
        if p.suffix=='.png':
            im=Image.open(p);size='%s × %s'%im.size;im.verify()
        if p.suffix=='.svg':size='1920 × 1080'
        if p.suffix in ['.json','.srt']:src='Mô phỏng và văn bản gốc'
        w.writerow([str(p.relative_to(out)),size,origin,src,'Dùng cho QuanTik. Giữ quyền của chủ sở hữu đối với logo và mascot. Không cấp lại quyền thương hiệu.',hashlib.sha256(p.read_bytes()).hexdigest()])
print(len(media),result)
