"""Independent fixed-precision reconciliation of trades, filings and reference fund."""
import csv, json
from decimal import Decimal as D
from pathlib import Path
from collections import defaultdict
P=Path(__file__).resolve().parent
def read(name):
    with (P/name).open() as fp:return list(csv.DictReader(fp))
b={(x['date'],x['symbol']):x for x in read('bars.csv')}
eq=read('equity.csv');orders=read('orders.csv')
assert len(eq)==64 and len(set(r['date'] for r in eq))==64
assert [r['date'] for r in eq if r['date']>='2026-09-21']==sorted({d for d,s in b if d>='2026-09-21'})
for t in read('votes.csv'):
    assert t['asof']<t['date'] and t['filed']<t['date']
for k in ['DE','TS','CIT','REN','SP500']:
    cash=D('1000000');shares=defaultdict(D)
    for row in eq:
        d=row['date']
        cash+=sum(D(b[d,s]['dividend'])*q for s,q in shares.items())
        for t in orders:
            if t['date']!=d or t['lane']!=k:continue
            s=t['symbol'];p=D(b[d,s]['open']);dq=D(t['quantity'])*(1 if t['side']=='BUY' else -1)
            shares[s]+=dq
            cash-=p*dq+abs(p*dq)*D('0.0005')
            assert shares[s]>=D('-1e-8')
        total=cash+sum(D(b[d,s]['close'])*q for s,q in shares.items())
        assert abs(total-D(row[k]))<D('0.000001') and cash>D('-0.000001')
    if k in ('TS','CIT','REN'):
        ff=[t for t in read('top12.csv') if t['fund']==k and t['rank']=='1']
        assert sorted(set(t['date'] for t in orders if t['lane']==k))==[next(r['date'] for r in eq if r['date']>t['filing_date']) for t in ff]
assert sum(int(i['n_matching']) for i in read('positions_crosscheck.csv'))==72
spy=D('1000000')/D('1.0005')*(D(b[eq[-1]['date'],'SPY']['close'])+sum(D(b[r['date'],'SPY']['dividend']) for r in eq[1:]))/D(b[eq[0]['date'],'SPY']['open'])
assert abs(spot:=spy-D(eq[-1]['SP500']))<D('0.01')
print('320 NAV, accounting, filing activation and SPY checks passed')
# Controls are supplementary experiments, never ranked as competitors.
controls=read('controls.csv')
assert [r['date'] for r in controls]==[r['date'] for r in eq]
for key in ['no_cap','equal_full','matched_spy']:
    trades=[t for t in read('control-trades.csv') if t['test']==key]
    holdings=defaultdict(D)
    cash=D('1000000')
    for r in controls:
        d=r['date']
        cash+=sum(q*D(b[d,s]['dividend']) for s,q in holdings.items())
        for t in trades:
            if t['date']!=d:continue
            s=t['symbol']
            delta=D(t['quantity'])*(1 if t['side']=='BUY' else -1)
            holdings[s]+=delta
            px=D(b[d,s]['open'])
            cash-=delta*px+abs(delta)*px*D('0.0005')
        votes=[v['symbol'] for v in read('votes.csv') if v['selected']=='1' and v['date']==d]
        if votes:
            gross=sum(q*D(b[d,s]['open']) for s,q in holdings.items())
            desired=1 if key!='matched_spy' else D(len(set(votes)))/3
            assert abs(gross/(cash+gross)-desired)<D('1e-10')
            for s,q in holdings.items():
                expected=1 if key=='matched_spy' else (D(votes.count(s))/3 if key=='no_cap' else D(s in votes)/len(set(votes)))
                assert abs(q*D(b[d,s]['open'])/gross-expected)<D('1e-10')
        nav=cash+sum(q*D(b[d,s]['close']) for s,q in holdings.items())
        assert abs(nav-D(r[key]))<D('0.000001') and cash>D('-0.000001')
assert all(float(row['DE'])==float(ctrl['base']) for row,ctrl in zip(eq,controls))
for i,row in enumerate(eq):
    for k in ('DE','REN','CIT','TS','SP500'):
        assert 1+sum(D(row[j])>D(row[k]) for j in ('DE','REN','CIT','TS','SP500'))==int(read('history.csv')[i][k])
    assert read('sessions.csv')[i]['leader']==max(('DE','REN','CIT','TS','SP500'),key=lambda k:D(row[k]))
assert sum(float(t['de_ret'])<float(t['spy_ret']) for t in read('sessions.csv'))==36
print('192 control NAV, allocations and daily rankings checked')
