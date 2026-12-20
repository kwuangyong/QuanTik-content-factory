"""Offline reconstruction. Standard library only. No model calls or results implied."""
from pathlib import Path
from datetime import date
import csv, json, math
from collections import defaultdict
from itertools import pairwise
ROOT=Path(__file__).resolve().parent
CAP=1_000_000.
START="2026-09-21"
END="2026-12-18"
MONTHS=['2026-10-16','2026-11-18',END]
FIRMS=['REN','CIT','TS']
LANES=['DE',*FIRMS,'SP500']
def read(name):
    with (ROOT/name).open() as f:return list(csv.DictReader(f))
def save(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def block(day):
    return next(i+1 for i,x in enumerate(MONTHS) if day<=x)
bars=defaultdict(dict)
for row in read("bars.csv"):
    if row['date']<'2026-09-11':continue
    bars[row['date']][row['symbol']]=[float(row[x]) for x in ('open','close','dividend')]
days=sorted(bars)
dates=[day for day in days if START<=day<=END]
assert len(dates)==64 and dates[0]==START and dates[-1]==END
assert all(set(bars[d])==set(bars[START]) for d in days)
reports={k:defaultdict(dict) for k in FIRMS}
for row in read("top12.csv"):
    if int(row['rank'])<=4:
        reports[row['fund']][row['filing_date']][row['ticker']]=int(row['value_usd'])
assert all(len(f)==2 and all(len(g)==4 for g in f.values()) for f in reports.values())
def week(d):return date.fromisoformat(d).isocalendar()[:2]
def trailing(day,s):
    i=days.index(day)
    assert i>=6
    return math.prod((bars[b][s][1]+bars[b][s][2])/bars[a][s][1] for a,b in pairwise(days[i-6:i]))-1
def simulate(key,fee=.0005,cap=True,freeze=False,full_equal=False,matched_spy=False):
    q=defaultdict(float);cash=prior=peak=CAP; peakday="START";last={}
    ledger=[];fills=[];votes=[];effects=[]
    for i,d in enumerate(dates):
        data=bars[d]; m=block(d)
        div=sum(v*data[s][2] for s,v in q.items())
        cash+=div
        prev=days[days.index(d)-1]
        qty0=q.copy()
        before=cash+sum(v*data[s][0] for s,v in q.items())
        used={k:max(dt for dt in f if dt<(START if freeze else d)) for k,f in reports.items()}
        target=defaultdict(float);turn=0.
        trade=(not i or (key in FIRMS and last[key]!=used[key]) or
               (key=='DE' and (used!=last or week(prev)!=week(d))))
        if trade:
            if key=='SP500':target['SPY']=1.
            elif key in FIRMS:
                b=reports[key][used[key]]
                for s,v in b.items():target[s]=v/sum(b.values())
            else:
                for k,dt in used.items():
                    assert dt<d
                    perf={s:trailing(d,s) for s in reports[k][dt]}
                    weak=min(perf,key=lambda s:(perf[s],s))
                    limited=cap and weak in target
                    if not limited:target[weak]+=1/3
                    for s,v in perf.items():
                        votes.append(dict(date=d,asof=prev,source=k,filed=dt,symbol=s,r5=v,selected=int(s==weak),duplicate_cash=int(s==weak and limited)))
                if full_equal:
                    target=defaultdict(float, {s:1/len(target) for s in target})
                if matched_spy:
                    target=defaultdict(float, {'SPY':sum(target.values())})
            names=sorted(set(target)|set(q))
            holding={s:q[s]*data[s][0] for s in names}
            # Solve for investable cash after both buy and sell costs.
            after=before
            for _ in range(12):
                after=before-fee*sum(abs(after*target[s]-holding[s]) for s in names)
            for s in names:
                px=data[s][0]; val=target[s]*after-holding[s]
                if abs(val)<1e-7:continue
                cost=fee*abs(val);turn+=abs(val)
                cash-=val+cost
                q[s]+=val/px
                if abs(q[s])<1e-9:q.pop(s)
                fills.append(dict(date=d,month=m,lane=key,symbol=s,side='BUY' if val>0 else 'SELL',quantity=abs(val)/px,open=px,usd=val,cost=cost,pre_nav=before,target=target[s]))
            assert abs(cash-(1-sum(target.values()))*after)<1e-5
        last=used
        assert cash>=-1e-5 and all(v>=0 for v in q.values())
        nav=cash+sum(v*data[s][1] for s,v in q.items())
        if nav>peak:peak=nav;peakday=d
        impact=0.
        for s in sorted(set(q)|set(qty0)):
            op,cl,income=data[s]
            pnl=qty0.get(s,0)*(op+income-bars[prev][s][1])+q.get(s,0)*(cl-op)
            impact+=pnl
            effects.append(dict(date=d,month=m,lane=key,symbol=s,pre_cost_pnl=pnl,shares_close=q.get(s,0)))
        assert abs(nav-prior-impact+fee*turn)<1e-5
        ledger.append(dict(date=d,month=m,lane=key,nav=nav,ret=nav/prior-1,peak_day=peakday,dd=nav/peak-1,cash=cash,turnover_usd=turn,cost=turn*fee,div=div))
        prior=nav
    return ledger,fills,votes,effects
def stats(rows):
    lo=min(rows,key=lambda t:t['dd']); result=dict(lane=rows[0]['lane'],final=rows[-1]['nav'],net=rows[-1]['nav']/CAP-1,mdd=lo['dd'],peak=lo['peak_day'],bottom=lo['date'],cost=sum(r['cost'] for r in rows))
    start=CAP
    for m in (1,2,3):
        group=[r for r in rows if r['month']==m]
        result[f'm{m}']=group[-1]['nav']/start-1
        result[f'cost{m}']=sum(r['cost'] for r in group)
        start=group[-1]['nav']
    return result
def first_lot(fills):
    first=fills[0];s=first['symbol'];qty=first['quantity']; pnl=-first['usd']-first['cost'];last=END
    for d in dates[1:]:
        pnl+=qty*bars[d][s][2]
        for f in fills:
            if f['date']==d and f['symbol']==s and f['side']=='SELL':
                dq=min(f['quantity'],qty)
                pnl+=dq*(f['open']-f['cost']/f['quantity']);qty-=dq
        if qty<1e-8:last=d;break
    return dict(**first,remaining=qty,pnl=pnl+qty*bars[END][s][1],last=last)
def run():
    sims={k:simulate(k) for k in LANES}
    ranks=sorted([stats(x[0]) for x in sims.values()],key=lambda x:-x['final'])
    for j,r in enumerate(ranks):r['rank']=1+sum(a['final']>r['final'] for a in ranks)
    eq=[];history=[]
    for i,d in enumerate(dates):
        line={k:v[0][i]['nav'] for k,v in sims.items()}
        eq.append(dict(date=d,month=block(d),**line,sample=0))
        history.append(dict(date=d,**{k:1+sum(u>v for u in line.values()) for k,v in line.items()}))
    for i,fn in enumerate(['daily','orders','votes','pnl']):
        save(fn+'.csv',[r for x in sims.values() for r in x[i]])
    save("equity.csv",eq)
    save("equity-bg11.csv",[dict(**r,initial_nav=CAP) for r in eq])
    save('history.csv',history);save('rank.csv',ranks)
    variants={n:simulate('DE',**cfg) for n,cfg in [('base',{}),('no_cap',dict(cap=False)),('equal_full',dict(full_equal=True)),('matched_spy',dict(matched_spy=True)),('no_fee',dict(fee=0)),('double_fee',dict(fee=.001)),('Q2_only',dict(freeze=True))]}
    save("variants.csv",[dict(test=n,**stats(v[0]))for n,v in variants.items()])
    save("cap.csv",[dict(date=a['date'],base=a['nav'],no_cap=b['nav'],delta=a['nav']-b['nav'])for a,b in zip(variants['base'][0],variants['no_cap'][0])])
    save("controls.csv",[dict(date=d,**{n:v[0][i]['nav'] for n,v in variants.items()}) for i,d in enumerate(dates)])
    save("control-trades.csv",[dict(test=n,**t) for n in ('no_cap','equal_full','matched_spy') for t in variants[n][1]])
    # Classify the sessions without implying a news cause. Rank is cumulative.
    sessions=[]
    for i,d in enumerate(dates):
        r=sims['DE'][0][i];spy=sims['SP500'][0][i]
        lead=max(LANES,key=lambda k:eq[i][k])
        event=max((t for t in sims['DE'][3] if t['date']==d),key=lambda t:abs(t['pre_cost_pnl']))
        direction='Tăng' if r['ret']>0 else ('Giảm' if r['ret']<0 else 'Đi ngang')
        rel='hơn' if r['ret']>spy['ret'] else ('kém' if r['ret']<spy['ret'] else 'bằng')
        sessions.append(dict(date=d,stage=r['month'],leader=lead,rank=history[i]['DE'],
            move=history[i-1]['DE']-history[i]['DE'] if i else '',
            de_ret=r['ret'],spy_ret=spy['ret'],category=f"{direction} · lợi suất {rel} SPY",
            driver=event['symbol'],pnl_before_cost=event['pre_cost_pnl'],fee=r['cost']))
    save('sessions.csv',sessions)
    stats_out=dict(first=first_lot(sims['DE'][1]),ranks=ranks,wild=max(sims['DE'][0],key=lambda r:abs(r['ret'])),wins=sum(eq[-1]['DE']>eq[-1][k] for k in FIRMS))
    (ROOT/'results.json').write_text(json.dumps(stats_out,indent=2))
if __name__=='__main__':run()
