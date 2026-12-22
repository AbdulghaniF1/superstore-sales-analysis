import sqlite3
from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
raw_csv = base_dir / "data" / "raw" / "Sample_ Superstore.csv"
clean_csv = base_dir / "data" / "processed" / "superstore_clean.csv"
db_path = base_dir / "sql" / "superstore.db"

# قراءة الملف الخام بأكثر من ترميز احتياطي
for enc in ("utf-8-sig", "cp1252", "latin1"):
    try:
        df = pd.read_csv(raw_csv, encoding=enc)
        break
    except UnicodeDecodeError:
        continue

# تنظيف أساسي: إزالة التكرارات وحذف الصفوف الفارغة بالكامل
before_rows = len(df)
df = df.dropna(how="all").drop_duplicates()

# توحيد أسماء الأعمدة لـ SQL
df.columns = [
    col.strip().lower().replace(" ", "_").replace("-", "_")
    for col in df.columns
]

# حفظ النسخة النظيفة
df.to_csv(clean_csv, index=False, encoding="utf-8-sig")

# تحميل إلى SQLite
conn = sqlite3.connect(db_path)
df.to_sql("orders", conn, if_exists="replace", index=False)
count = conn.execute("SELECT COUNT(*) FROM orders;").fetchone()[0]
conn.close()

print(f"الأصل: {before_rows} صف | بعد التنظيف: {len(df)} صف | في SQLite: {count} صف")
