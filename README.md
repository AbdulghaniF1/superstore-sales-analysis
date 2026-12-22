# Superstore Sales & Profitability Analysis

End-to-end data analysis project built on the **Sample Superstore** dataset using **Excel**, **SQLite (SQL)**, and **Python** inside VS Code.

## Key Metrics
- **Total Orders:** 5,009
- **Total Sales:** $2,297,200.86
- **Total Profit:** $286,397.02
- **Profit Margin:** 12.47%

## Category Breakdown
| Category | Sales ($) | Profit ($) | Avg. Discount (%) |
| :--- | ---: | ---: | ---: |
| Technology | 836,154.03 | 145,454.95 | 13.23 |
| Office Supplies | 719,047.03 | 122,490.80 | 15.73 |
| Furniture | 741,999.80 | 18,451.27 | 17.39 |

## Key Findings
- **Furniture** generates higher sales than **Office Supplies**, yet its profit is drastically lower due to heavy discounting (17.39% average).
- Loss-making sub-categories are led by **Tables** (-$17,725.48), **Bookcases** (-$3,472.56), and **Supplies** (-$1,189.10).

## Visuals
![Sales vs Profit by Category](charts/profit_by_category.png)
![Loss-Making Sub-Categories](charts/top_losses_subcategories.png)
![Monthly Sales Trend](charts/monthly_sales_trend.png)
- [Interactive Tableau Dashboard](https://public.tableau.com/app/profile/YOUR_PROFILE/viz/YOUR_VIZ)

## Project Structure
- `data/raw/` — Original dataset
- `data/processed/` — Cleaned CSV (`superstore_clean.csv`)
- `sql/` — Data loader (`load_data.py`), SQLite DB, and analysis runner (`run_analysis.py`)
- `notebooks/` — Chart generation script (`generate_charts.py`)
- `charts/` — Exported visualizations

## How to Run
```bash
pip install -r requirements.txt
python sql/load_data.py
python sql/run_analysis.py
python notebooks/generate_charts.py
