"""Extract six public 13F subsets using ZipLime point-in-time SEC mirror, December 2026."""
import csv
import hashlib
import json
from pathlib import Path
import urllib.request
import duckdb

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'raw'
VER = '507865d4146bd983d90999ab4bfcc9f6c0532a1e'
URL = f'https://huggingface.co/datasets/ZipLime/institutional-portfolio-13f/resolve/{VER}/'
PARTS = ('part-0000', 'update-20261113T090057Z', 'update-20261118T104712Z')
NAMES = ('filings', 'holdings')
RAW.mkdir(exist_ok=True)
manifest = []
for table in NAMES:
    for stamp in PARTS:
        rel = f'{table}/knowledge_year=2026/{stamp}.parquet'
        file = RAW / rel.replace('/', '-')
        if not file.exists():
            urllib.request.urlretrieve(URL + 'data/' + rel, file)
        with file.open('rb') as stream:
            sha = hashlib.file_digest(stream, 'sha256').hexdigest()
        manifest.append(dict(file=file.name, sha256=sha, url=URL + 'data/' + rel))
if (ROOT / "source_manifest.json").exists():
    assert manifest == json.loads((ROOT / "source_manifest.json").read_text())
else:
    (ROOT / "source_manifest.json").write_text(json.dumps(manifest, indent=2) + '\n')

c=duckdb.connect()
c.execute("set timezone='UTC'")
c.execute("set threads=3")
c.execute("set memory_limit='1200MB'")
for table in NAMES:
    c.read_parquet([str(RAW / f"{table}-knowledge_year=2026-{s}.parquet") for s in PARTS],
                   union_by_name=True).filter("""
                   manager_cik in ('0001037389','0001179392','0001423053')
                   and period_of_report in ('2026-06-30','2026-09-30')
                   """).create_view(table)

assert c.sql('select count(*) from filings').fetchall()[0] == (7,)
assert c.sql('''select count(*) from filings f join (
  select accession_number, count(*) n, sum(value_usd) amount from holdings group by 1
) h using (accession_number) where f.control_totals_match and f.table_entry_total=h.n
and f.table_value_total=amount and not f.knowledge_estimated''').fetchall()[0] == (7,)
assert c.sql('''select amendment_type from filings where is_amendment''').fetchall() == [('RESTATEMENT',)]
# Within the top ranks of the included filings these are the only non-stock tickers.
# Exclusions are listed by CUSIP, not the manager-specific abbreviated class name.
c.execute("""create view portfolio as select
  case manager_cik when '0001037389' then 'REN' when '0001179392' then 'TS' else 'CIT' end as fund,
  manager_name, manager_cik, period_of_report, filing_date, accepted_at at time zone 'America/New_York' accepted_et,
  form_type, amendment_type, accession_number, table_entry_total, table_value_total::bigint table_value_usd,
  primary_doc_url, info_table_url, row_number() over
    (partition by manager_cik, period_of_report order by accepted_at desc)=1 as chosen
  from filings""")
c.execute("""create view subset as
  with a as (select accession_number, cusip, min(ticker) ticker, min(issuer_name) issuer,
  min(title_of_class) share_class, sum(value_usd)::bigint value_usd,
  sum(shares_or_principal)::bigint shares, count(*) n_lines, bool_or(value_flagged) flag
  from holdings where put_call is null and shares_or_principal_type='SH' group by 1,2)
  select *, case when cusip in ('464287200','78462F103','46090E103','00214Q104','77926X320') then 'ETF'
  when share_class in ('COM','COM NEW','CL A','CL A COM','CL B NEW','CAP STK CL A','CAP STK CL C','CLASS A COM STK','COM SER A','N Y REGISTRY SHS') then 'Stock'
  else 'Other' end as category from a""")
c.execute("""create view ranked as select *, row_number() over (partition by accession_number order by value_usd desc, cusip) as rank
from subset join portfolio using(accession_number) where category='Stock'""")
assert not c.sql("select * from ranked where rank <= 12 and (ticker is null or flag)").fetchall()
assert not c.sql("""select * from subset s join (select accession_number,value_usd floor_usd from ranked where rank=12) p
using(accession_number) where category='Other' and value_usd>=floor_usd""").fetchall()
def export(name, sql):
    c.sql(sql).write_csv(str(ROOT / name),header=True)
export('filings.csv', 'select * from portfolio order by filing_date, fund')
export('top12.csv', """select fund,manager_cik,period_of_report,filing_date,accepted_et,accession_number,rank,ticker,cusip,
issuer,share_class,shares,value_usd,n_lines,info_table_url from ranked where chosen and rank<=12
order by fund,period_of_report,rank""")
export('citadel_revision.csv',"""select filing_date,accession_number,rank,ticker,cusip,value_usd,shares from ranked
where fund='CIT' and period_of_report = '2026-06-30' and rank<=12 order by filing_date,rank""")
print(c.sql("""select fund,period_of_report,string_agg(ticker, ', ' order by rank)
from ranked where chosen and rank<=12 group by 1,2 order by 1,2""").fetchall())
