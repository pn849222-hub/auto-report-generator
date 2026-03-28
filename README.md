# 🤖 Automated Sales Report Generator

A Python script that automatically generates a professional PDF report
from raw sales data — including KPI summary, charts, and top products.

---

## 📄 Sample Output

The script generates a PDF report containing:
- **Executive Summary** — Total Revenue, Profit, Orders, Margin
- **Sales by Category** — Horizontal bar chart
- **Yearly Sales Trend** — Line chart
- **Top 5 Products** — Ranked by revenue

---

## 🛠️ Tech Stack

- **Python 3.x**
- **fpdf2** — PDF generation
- **pandas** — data processing
- **matplotlib** — chart generation

---

## ⚙️ How to Run
```bash
git clone https://github.com/pn849222-hub/auto-report-generator.git
cd auto-report-generator
pip install fpdf2 pandas matplotlib seaborn
python report_generator.py
```

Output saved to `outputs/sales_report.pdf`

---

## 💡 Use Case

This type of automated reporting is used in real companies to:
- Send weekly/monthly performance reports
- Replace manual Excel reporting
- Schedule with cron jobs for fully automated delivery

---

*Part of a Data Analytics portfolio for OJT applications.*