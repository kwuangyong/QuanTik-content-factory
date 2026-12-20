"""Optional rebuild with DuckDB from the snapshot downloaded by get_prices.py."""
from pathlib import Path
import duckdb

root = Path(__file__).resolve().parent
db = duckdb.connect()
db.read_parquet(str(root/'raw/stock_prices.parquet')).create_view("prices")
db.read_csv(str(root/'bars.csv')).create_view("bars")
db.sql("""
select p.report_date as date, p.symbol,p.open,p.high,p.low,p.close,p.volume
from prices p join bars b on p.symbol=b.symbol and p.report_date=b.date
where p.report_date >= '2026-09-11' and p.open=b.open and p.close=b.close
order by p.report_date,p.symbol
""").write_csv(str(root/'ohlc.csv'),header=True)
