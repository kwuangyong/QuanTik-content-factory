"""Film cues and checks for this particular replay. Stop if the story changes."""
from replay import *
def generate():
    eq={r['date']:r for r in read('equity.csv')}
    days_rank={r['date']:r for r in read('history.csv')}
    info=json.loads((ROOT/'results.json').read_text())
    a=info['first'];b=info['wild']
    assert a['symbol']=='AMZN' and a['last']=='2026-10-05' and a['pnl']<0
    assert b['date']=='2026-11-23' and b['ret']>0
    ranks={r['lane']:r for r in info['ranks']}
    de=ranks['DE']
    assert de['bottom']=='2026-11-20' and de['rank']==1 and info['wins']==3
    assert list(ranks)==['DE','SP500','CIT','TS','REN']
    variants={v["test"]:float(v["final"])for v in read("variants.csv")}
    assert variants['no_cap']<variants['equal_full']<CAP<de['final']
    def nav(day,k='DE'):return float(eq['2026-'+day][k])
    def lead(day):return nav(day)-nav(day,'SP500')
    assert days_rank['2026-09-21']['DE']=='5' and days_rank['2026-11-18']['DE']=='1'
    assert days_rank['2026-12-15']['DE']=='2' and days_rank['2026-12-16']['DE']=='1'
    assert nav('12-16')<CAP<nav('12-17')
    assert len({r['symbol'] for r in read('pnl.csv') if r['date']==de['bottom'] and r['lane']=='DE'})==2
    overnight=next(float(t['pre_nav']) for t in read('orders.csv') if t['lane']=='DE' and t['date']==b['date'])-nav('11-20')
    gap_by_name={t['symbol']:float(t['shares_close'])*(bars[b['date']][t['symbol']][0]-bars[de['bottom']][t['symbol']][1]) for t in read('pnl.csv') if t['date']==de['bottom'] and t['lane']=='DE'}
    assert set(gap_by_name)=={'INTC','NVDA'} and math.isclose(overnight,sum(gap_by_name.values()))
    change=b['nav']-nav('11-20')
    signal=read('votes.csv')
    f=dict(PEAK=nav('10-01'),SHORTFALL=nav('10-01')-nav('11-23'),BACK=nav('11-23'),LOST=nav('10-01')-nav('11-20'),START=CAP,OPEN_JUMP=overnight,DAY_CHANGE=change,INTRADAY=change-overnight,
      GAP_SHARE=overnight/change*100,INITIAL_LOSS=-a['pnl'],RANK1=days_rank[MONTHS[0]]['DE'],
      INITIAL_FALL=-float(next(t['r5'] for t in signal if t['symbol']=='AMZN' and t['date']==START))*100,
      VALUE1=nav('10-16'),VALUE2=nav('11-18'),LOSS2=CAP-nav('11-18'),EDGE2=lead('11-18'),LOW=nav('11-20'),
      MDD=-de['mdd']*100,REBOUND=b['ret']*100,NET=de['net']*100,FIN=de['final'],DE_GAIN=de['final']-CAP,
      SPY_LOSS=-ranks['SP500']['net']*100,FEES=de['cost'],BILL2=de['cost2'],NO_CAP=variants['no_cap'],NO_CAP_LOSS=CAP-variants['no_cap'],EQUAL_LOSS=CAP-variants['equal_full'],DIFF=de['final']-variants['no_cap'],
      N_TURNS=len(set(t['date'] for t in signal)),N_REPEATS=len(set(t['date'] for t in signal if t['duplicate_cash']=='1')),
      LAG=-lead('12-15'),LEAD=lead('12-16'),LEAD_FINAL=lead('12-18'),
      REN_DAY=date.fromisoformat(max(reports['REN'])).day,OTHER_DAY=date.fromisoformat(max(reports['TS'])).day,
      NOV_REN=13,NOV_OTHERS=17,N=4,WINDOW=5,BEHIND=sum(float(t['de_ret'])<float(t['spy_ret']) for t in read('sessions.csv')),PERIOD=len(eq),FEE_PCT=.05)
    assert {t['date'] for t in read('orders.csv') if t['lane']=='REN'}=={START,'2026-11-13'}
    for k in ['CIT','TS']:assert {t['date'] for t in read('orders.csv') if t['lane']==k}=={START,'2026-11-17'}
    (ROOT/'facts.json').write_text(json.dumps(f,indent=2))
    return f
if __name__=='__main__':print(generate())
