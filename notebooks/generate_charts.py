import sqlite3
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

base_dir = Path(__file__).resolve().parent.parent
db_path = base_dir / "sql" / "superstore.db"
charts_dir = base_dir / "charts"
charts_dir.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")
conn = sqlite3.connect(db_path)

# 1. المبيعات والأرباح حسب الفئة
cat_df = pd.read_sql_query(
    """
    SELECT category, SUM(sales) AS sales, SUM(profit) AS profit
    FROM orders
    GROUP BY category
    ORDER BY profit DESC
    """,
    conn,
)
fig, ax = plt.subplots(figsize=(8, 4.5))
cat_melted = cat_df.melt(id_vars="category", var_name="metric", value_name="amount")
sns.barplot(data=cat_melted, x="category", y="amount", hue="metric", ax=ax)
ax.set_title("Sales vs Profit by Category")
ax.set_xlabel("")
ax.set_ylabel("USD")
plt.tight_layout()
plt.savefig(charts_dir / "profit_by_category.png", dpi=200)
plt.close()

# 2. الفئات الفرعية الخاسرة فقط
loss_df = pd.read_sql_query(
    """
    SELECT sub_category, SUM(profit) AS profit
    FROM orders
    GROUP BY sub_category
    HAVING SUM(profit) < 0
    ORDER BY profit ASC
    """,
    conn,
)
fig, ax = plt.subplots(figsize=(8, 4.5))
sns.barplot(data=loss_df, x="profit", y="sub_category", ax=ax, color="#c0392b")
ax.set_title("Loss-Making Sub-Categories")
ax.set_xlabel("Total Profit (USD)")
ax.set_ylabel("")
plt.tight_layout()
plt.savefig(charts_dir / "top_losses_subcategories.png", dpi=200)
plt.close()

# 3. المبيعات الشهرية
orders_df = pd.read_sql_query("SELECT order_date, sales FROM orders", conn)
orders_df["order_date"] = pd.to_datetime(orders_df["order_date"], format="mixed", errors="coerce")
orders_df = orders_df.dropna(subset=["order_date"])
orders_df["year_month"] = orders_df["order_date"].dt.to_period("M").astype(str)
monthly = orders_df.groupby("year_month", as_index=False)["sales"].sum()

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(monthly["year_month"], monthly["sales"], marker="o", linewidth=1.8)
ax.set_title("Monthly Sales Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Sales (USD)")
step = max(1, len(monthly) // 10)
ax.set_xticks(monthly["year_month"][::step])
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(charts_dir / "monthly_sales_trend.png", dpi=200)
plt.close()

conn.close()
print("تم إنشاء الرسوم في مجلد charts/")
