import sqlite3
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent
db_path = base_dir / "sql" / "superstore.db"
sql_path = base_dir / "sql" / "analysis.sql"

conn = sqlite3.connect(db_path)
cur = conn.cursor()

queries = {
    "الإجمالي العام": """
        SELECT
            COUNT(DISTINCT order_id) AS total_orders,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            ROUND(SUM(profit) * 100.0 / NULLIF(SUM(sales), 0), 2) AS profit_margin_pct
        FROM orders;
    """,
    "حسب الفئة (Category)": """
        SELECT
            category,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            ROUND(AVG(discount) * 100, 2) AS avg_discount_pct
        FROM orders
        GROUP BY category
        ORDER BY total_profit DESC;
    """,
    "أكثر 5 فئات فرعية خسارة": """
        SELECT
            sub_category,
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit
        FROM orders
        GROUP BY sub_category
        ORDER BY total_profit ASC
        LIMIT 5;
    """,
}

for title, q in queries.items():
    print(f"\n=== {title} ===")
    rows = cur.execute(q).fetchall()
    cols = [d[0] for d in cur.description]
    print(" | ".join(cols))
    for r in rows:
        print(" | ".join(str(x) for x in r))

conn.close()
