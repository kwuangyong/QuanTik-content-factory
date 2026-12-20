"""Rebuild small price inputs from three public mirror files. Requires DuckDB."""
import hashlib,json,urllib.request,shutil
from pathlib import Path
import duckdb
base=Path(__file__).resolve().parent
raw=base/'raw'
raw.mkdir(exist_ok=True)
db=duckdb.connect()
manifest=base/'prices_manifest.json'
expected=json.loads(manifest.read_text()) if manifest.exists() else {}
sources={}
for name in ('stock_prices','stock_dividend_events','stock_split_events'):
    url=f"https://huggingface.co/datasets/defeatbeta/yahoo-finance-data/resolve/4f9078cf20fcbec475d9f8d7be1e9a226fce4f4e/data/US/{name}.parquet"
    path=raw/(name+'.parquet')
    if not path.exists():
        with urllib.request.urlopen(url,timeout=180) as src,path.open('wb') as f:
            shutil.copyfileobj(src,f)
    with path.open('rb') as f:
        h=hashlib.file_digest(f,'sha256').hexdigest()
    sources[name]=dict(url=url,sha256=h)
    if expected:assert sources[name]==expected[name]
    db.read_parquet(str(path)).create_view(name)
db.read_csv(str(base/'top12.csv')).create_view('hold')
db.sql("create view universe as select distinct ticker symbol from hold where rank<=4 union select 'SPY'")
assert db.sql("select count(*) from stock_split_events join universe using(symbol) where report_date between '2026-06-30' and '2026-12-18'").fetchall()[0][0]==0
db.sql("""select symbol, p.report_date as date,p.open,p.close,coalesce(d.amount,0) as dividend
from stock_prices p join universe using(symbol)
left join stock_dividend_events d using(symbol,report_date)
where p.report_date between '2026-09-11' and '2026-12-18' or p.report_date='2026-06-30' order by 2,1""").write_csv(str(base/'bars.csv'),header=True)
db.sql("""select fund,period_of_report,ticker,shares,value_usd,close,value_usd/shares as implied,
round(abs(value_usd/shares-close)/close*100,5) as delta_pct from hold h join stock_prices p on h.ticker=p.symbol and h.period_of_report=p.report_date where rank<=4 order by 1,2,3""").write_csv(str(base/'implied.csv'),header=True)
manifest.write_text(json.dumps(sources,indent=2))
