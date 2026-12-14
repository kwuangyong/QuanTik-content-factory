"""Chạy sau lab.py. So sánh ghép cặp cùng lịch, cùng vốn, cùng độ trễ."""
from itertools import product
import json
import re
import numpy as np
import lab as h


def oracle_check():
    # Vét cạn đường ẩn trên chuỗi ngắn, kiểm độc lập ba thuật toán.
    x = np.array([[.15, -.33, -2.5, .67, .1]])
    theta = tuple(t[None] for t in (h.P,h.MU,h.SD))
    f,g,_,_ = h.infer(x,theta)
    for n in range(1,x.shape[1]+1):
        states = np.array(list(product(range(2),repeat=n)))
        w = .5*h.P[states[:,:-1],states[:,1:]].prod(1)
        w *= (np.exp(-.5*((x[0,:n]-h.MU[states])/h.SD[states])**2)/h.SD[states]).prod(1)
        post = w @ (states==0) / w.sum()
        assert np.isclose(f[0,n-1,0],post[-1])
    assert np.allclose(g[0,:,0],post)
    assert np.array_equal(h.viterbi(x,theta)[0],states[w.argmax()])
    reverse = (theta[0][:,::-1,::-1],theta[1][:,::-1],theta[2][:,::-1])
    assert np.allclose(h.infer(x,reverse)[0][:,:,1],f[:,:,0])


def compare():
    x = np.stack([h.simulate(i)[0] for i in range(h.RUNS)])
    th = h.fit(x)
    f,g,_,_ = h.infer(x,th)
    path = h.viterbi(x,th)
    walk, models = h.walk(x)
    for p in (f,g):
        assert np.allclose(p.sum(2),1) and np.isfinite(p).all()
    # Kiểm tại ranh giới và giữa hai lần fit bằng cách cắt thật sự phần tương lai.
    for t in [h.WARM-1,h.WARM,h.WARM+h.STEP-1,h.N-2]:
        end = h.WARM+((t+1-h.WARM)//h.STEP)*h.STEP
        sub = h.fit(x[:1,:end])
        trimmed = h.forward(h.likelihood(x[:1,:t+1],sub),sub[0])
        assert np.isclose(trimmed[0,-1,0],walk[0,t])
    A,B,C,V = [h.pnl(p,x) for p in (g[:,:,0],walk,f[:,:,0],path==0)]
    # D là phản ví dụ dán nhãn: chọn bên thắng sau khi đã xem tập đánh giá.
    other = x[:,h.WARM:]-B
    D = np.maximum(B.sum(1),other.sum(1))
    a,b,c,v = [u.sum(1) for u in (A,B,C,V)]
    gap = a-b
    assert np.allclose((a-c)+(c-b),gap)
    assert (gap>0).any() and (gap<0).any()
    h.write_csv('theo-seed.csv','seed A_smooth B_walk C_full_filter V_full_path A_minus_B opposite_B D_hindsight',
        ((i,*(round(t[i],6) for t in (a,b,c,v,gap,other.sum(1),D))) for i in range(h.RUNS)))
    h.write_csv('duong-diem.csv','day last_fit A_signal B_signal A_total B_total C_total V_total',
        ((t+1,h.WARM+(i//h.STEP)*h.STEP,int(g[0,t-1,0]>h.CUT),int(walk[0,t-1]>h.CUT),
          *(round(u[0,:i+1].sum(),6) for u in (A,B,C,V))) for i,t in enumerate(range(h.WARM,h.N))))
    hist, edges = np.histogram(gap,bins=np.arange(5*np.floor(gap.min()/5),5*np.ceil(gap.max()/5)+5,5))
    assert hist.sum()==h.RUNS
    h.write_csv('phan-bo.csv','from_pp to_pp count',zip(edges[:-1],edges[1:],hist))
    return dict(seeds=h.RUNS,days=h.N,warm=h.WARM,step=h.STEP,test=h.N-h.WARM,
                threshold=h.CUT,iterations=h.ITER,states=len(h.MU),
                A_higher=int((gap>0).sum()),ties=int((gap==0).sum()),B_higher=int((gap<0).sum()),
                median_gap=float(np.median(gap)),median_AC=float(np.median(a-c)),
                median_CB=float(np.median(c-b)),seed0={k:float(u[0]) for k,u in
                zip(['A','B','C','V','opposite','D'],[a,b,c,v,other.sum(1),D])},
                switched=int((D>b).sum()),seed=int(0),P=h.P.tolist(),mu=h.MU.tolist(),sd=h.SD.tolist())


DIGITS = 'không một hai ba bốn năm sáu bảy tám chín'.split()


def vi(n):
    if n < 0:
        return 'âm '+vi(-n)
    if n < 10:
        return DIGITS[n]
    if n >= 100:
        a,b = divmod(n,100)
        return vi(a)+' trăm'+((' lẻ ' if b<10 else ' ')+vi(b) if b else '')
    a,b = divmod(n,10)
    tens = 'mười' if a==1 else vi(a)+' mươi'
    unit = 'mốt' if b==1 and a>1 else 'lăm' if b==5 else DIGITS[b]
    return tens+(' '+unit if b else '')


def values():
    oracle_check()
    d = compare()
    m = h.main()
    d['mutation'] = m
    spoken = {}
    def add(k,v,places=0):
        rendered = f'{v:.{places}f}'
        left,_,right = rendered.partition('.')
        words = vi(int(left))
        if right:
            words += ' phẩy '+' '.join(vi(int(c)) for c in right)
        spoken[k] = dict(value=v,display=rendered.replace('.',','),words=words)
    for k in ['days','seeds','warm','step','test','states','A_higher','B_higher','switched']:
        add(k,d[k])
    add('day',m['day'])
    add('tomorrow',m['tomorrow'])
    add('threshold_pct',100*h.CUT)
    add('original_pct',m['original'],2)
    add('edit_pct',m['edit'])
    add('smooth_pct',100*m['smooth'])
    add('changed_pct',100*m['changed'],1)
    add('filter_pct',100*m['filtered'],1)
    add('gap_pp',d['median_gap'],2)
    for k in 'ABC':
        add(k+'_pp',d['seed0'][k],2)
    # Đếm cấu trúc bài và độ trễ trực tiếp từ các mốc.
    add('lag',m['tomorrow']-m['day'])
    add('leaks',len(['fit','decode','label']))
    add('changed_cells',int(np.count_nonzero(
        np.loadtxt(h.ROOT/'quan-sat.csv',delimiter=',',skiprows=1,usecols=1) !=
        np.loadtxt(h.ROOT/'quan-sat.csv',delimiter=',',skiprows=1,usecols=2))))
    d['spoken'] = spoken
    return d


def check(d):
    src = (h.ROOT/'loi-mau.txt').read_text(encoding='utf8').strip()
    words = {k:v['words'] for k,v in d['spoken'].items()}
    assert set(re.findall(r'{(\w+)}',src)) == set(words)
    voice = src.format(**words)
    def read(n):
        return (h.ROOT/n).read_text(encoding='utf8').strip()
    assert voice == read('loi-doc.txt') and not re.search(r'\d|[{}]',voice)
    script = read('kich-ban.md').split('*Thẻ cuối')[0]
    def extract(s):
        clean = re.sub(r'~~~python.*?~~~','',s,flags=re.S)
        return '\n\n'.join(line for line in clean.splitlines()
                           if line and not line.startswith(('#','*','|','>')))
    assert extract(script)==voice
    assert extract(script.split('## 00:30')[0])==read('loi-hook.txt')
    assert script.count('\n## ')==9
    assert d['A_higher']+d['B_higher']+d['ties']==d['seeds']
    assert d['mutation']['path']!=d['mutation']['path_edit']
    assert d['seed0']['A']>0>d['seed0']['B']
    assert round(d['mutation']['smooth']*100)==int(d['spoken']['smooth_pct']['display'])


def sync_demo(d):
    page = h.ROOT/'thu-nghiem.html'
    m = d['mutation']
    start = m['day'] - 10
    rows = np.loadtxt(h.ROOT/'trang-thai.csv', delimiter=',',skiprows=1)
    data = dict(mutation=m,start=start,window=rows[start-1:start+20,3:5].tolist())
    before, tail = page.read_text(encoding='utf8').split('/*DATA*/')
    after = tail.split('/*END*/')[1]
    page.write_text(before+'/*DATA*/'+json.dumps(data)+'/*END*/'+after, encoding='utf8')


if __name__=='__main__':
    result = values()
    check(result)
    sync_demo(result)
    (h.ROOT/'so-lieu.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('OK · HMM, kiểm tra rò rỉ, số và lời thoại')
