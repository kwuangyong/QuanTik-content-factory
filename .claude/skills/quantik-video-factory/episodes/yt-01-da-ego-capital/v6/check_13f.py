"""Independent ingestion check of raw filing data, not a second economic observation."""
from pathlib import Path
import hashlib
import json
import urllib.request
import duckdb

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'raw'
VERSION = "507865d4146bd983d90999ab4bfcc9f6c0532a1e"
MIRROR = f"https://huggingface.co/datasets/ZipLime/institutional-portfolio-13f/resolve/{VERSION}/"
XOOMAR = 'https://huggingface.co/datasets/XOOMAR/sec-13f-holdings/resolve/8c954e685779927177f2b6ed346385720170757d/sec-13f-holdings.csv'
FINZ = 'https://huggingface.co/datasets/FinzData/sec-13f-institutional-ownership/resolve/177b6e3bb9279f954ed8ed7ab582dcd059fb17d7/data/managers.parquet'
sources = [(RAW/'xoomar.csv', XOOMAR), (RAW/'finzdata-managers.parquet', FINZ)]
metadata = ROOT/'crosscheck_manifest.json'
if metadata.exists():
    prior = json.loads(metadata.read_text())
    sources.extend((RAW/x['file'], x['url']) for x in prior[2:])
else:
    sources.extend((p, MIRROR+'data/filings/knowledge_year=2026/'+p.name.split('2026-',1)[1])
                   for p in sorted(RAW.glob('filings-knowledge_year=2026-*.parquet')))
entries = []
for file, url in sources:
    if not file.exists():
        urllib.request.urlretrieve(url, file)
    with file.open('rb') as stream:
        sha = hashlib.file_digest(stream, 'sha256').hexdigest()
    entries.append(dict(file=file.name, url=url, sha256=sha))
if metadata.exists():
    assert prior == entries
else:
    metadata.write_text(json.dumps(entries, indent=2)+'\n')
c=duckdb.connect()
c.read_parquet([str(file) for file,_ in sources[2:]],union_by_name=True).create_view("all_f")
c.read_csv(str(ROOT/"filings.csv"),all_varchar=True).create_view("used_f")
assert c.sql("""select count(*) from all_f where manager_cik in (select manager_cik from used_f)
 and period_of_report in ('2026-06-30','2026-09-30') and accession_number not in (select accession_number from used_f)""").fetchall()==[(0,)]
c.read_csv(str(ROOT/"top12.csv"),all_varchar=True).create_view("z")
c.read_csv(str(RAW/"xoomar.csv"),all_varchar=True).create_view("source_x")
c.read_parquet(str(RAW/"finzdata-managers.parquet")).create_view("source_f")
q = c.sql("""with x as (select cik, quarter,cusip,sum(value_usd::decimal(18,4)) v,
    sum(shares::decimal(18,4)) s from source_x where put_call is null group by 1,2,3)
    select fund,period_of_report,count(*) n_checked,
    sum((z.value_usd::bigint=x.v and z.shares::bigint=x.s)::int) n_matching
    from z left join x on manager_cik=cik and period_of_report=quarter and z.cusip=x.cusip
    group by 1,2 order by 1,2""")
assert len(q.fetchall())==6 and all((r[2],r[3])==(12,12) for r in q.fetchall())
q.write_csv(str(ROOT/'positions_crosscheck.csv'),header=True)
c.sql("""select f.fund,f.manager_cik,f.period_of_report,f.filing_date,
    s.filing_date finz_date,f.table_value_usd,s.value_usd finz_total
    from used_f f join source_f s on s.cik::int=f.manager_cik::int and f.period_of_report=s.period_end::varchar
    order by 1""").write_csv(str(ROOT/'dates_crosscheck.csv'),header=True)
print("54 filing ledger partitions searched. Matched shares and USD on all 72 selected rows.")
