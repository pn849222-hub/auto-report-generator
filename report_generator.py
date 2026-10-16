# Automated Sales Report Generator
# Author: Nguyen Vu Truong Phuc
# Description: Auto-generates a PDF report from Superstore data

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")
from fpdf import FPDF
import os
from datetime import datetime

# ── Config ───────────────────────────────────────────────
DATA_PATH  = r"D:\GitHubProfilio\sales-data-analysis\data\superstore.csv"
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── 1. Load Data ──────────────────────────────────────────
df = pd.read_csv(DATA_PATH, encoding="latin-1")
df.columns = df.columns.str.strip().str.replace(" ", "_")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Year"] = df["Order_Date"].dt.year

print("Data loaded:", df.shape)

# ── 2. Generate Charts ────────────────────────────────────

# Chart 1: Sales by Category
cat = df.groupby("Category")["Sales"].sum().sort_values()
plt.figure(figsize=(8, 4))
plt.barh(cat.index, cat.values, color=["#FF9800","#4CAF50","#2196F3"])
plt.title("Sales by Category")
plt.xlabel("Total Sales ($)")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/chart_category.png", dpi=120)
plt.close()

# Chart 2: Yearly trend
yearly = df.groupby("Year")["Sales"].sum()
plt.figure(figsize=(8, 4))
plt.plot(yearly.index, yearly.values, marker="o", color="#2196F3", linewidth=2)
plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Sales ($)")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/chart_yearly.png", dpi=120)
plt.close()

print("Charts generated!")

# ── 3. Build PDF Report ───────────────────────────────────
class SalesReport(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(33, 150, 243)
        self.cell(0, 12, "Superstore Sales Report", align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "", 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 6, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

pdf = SalesReport()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# ── Section 1: KPI Summary ────────────────────────────────
pdf.set_font("Helvetica", "B", 13)
pdf.set_text_color(33, 33, 33)
pdf.cell(0, 10, "Executive Summary", new_x="LMARGIN", new_y="NEXT")
pdf.set_draw_color(33, 150, 243)
pdf.set_line_width(0.5)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(4)

kpis = [
    ("Total Revenue",  f"${df['Sales'].sum():,.0f}"),
    ("Total Profit",   f"${df['Profit'].sum():,.0f}"),
    ("Total Orders",   f"{len(df):,}"),
    ("Profit Margin",  f"{df['Profit'].sum()/df['Sales'].sum()*100:.1f}%"),
]

pdf.set_font("Helvetica", "", 11)
for label, value in kpis:
    pdf.set_text_color(80, 80, 80)
    pdf.cell(80, 8, f"  {label}:", new_x="RIGHT", new_y="LAST")
    pdf.set_text_color(33, 150, 243)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(60, 8, value, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)

pdf.ln(4)

# ── Section 2: Charts ─────────────────────────────────────
pdf.set_font("Helvetica", "B", 13)
pdf.set_text_color(33, 33, 33)
pdf.cell(0, 10, "Sales Analysis", new_x="LMARGIN", new_y="NEXT")
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(4)

pdf.image(f"{OUTPUT_DIR}/chart_category.png", x=10, w=190)
pdf.ln(4)
pdf.image(f"{OUTPUT_DIR}/chart_yearly.png", x=10, w=190)
pdf.ln(4)

# ── Section 3: Top 5 Products ─────────────────────────────
pdf.set_font("Helvetica", "B", 13)
pdf.set_text_color(33, 33, 33)
pdf.cell(0, 10, "Top 5 Products by Revenue", new_x="LMARGIN", new_y="NEXT")
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(4)

top5 = df.groupby("Product_Name")["Sales"].sum().sort_values(ascending=False).head(5)
pdf.set_font("Helvetica", "", 10)
for i, (name, sales) in enumerate(top5.items(), 1):
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 7, f"  {i}. {name[:60]}  -  ${sales:,.0f}", new_x="LMARGIN", new_y="NEXT")


# ── Save PDF ──────────────────────────────────────────────
pdf_path = f"{OUTPUT_DIR}/sales_report.pdf"
pdf.output(pdf_path)
print(f"\nPDF report saved: {pdf_path} ✓")