import requests
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image as RLImage, Table
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

# ===== Step 1: Extract =====
print("📡 Fetching sales data from API...")
url = "https://dummyjson.com/carts"
response = requests.get(url)
data = response.json()["carts"]

# Flatten API data
rows = []
for cart in data:
    for product in cart["products"]:
        rows.append({
            "Date": datetime.now().strftime("%Y-%m-%d"),  # Dummy date
            "Region": f"Region {cart['id'] % 4 + 1}",  # Fake region mapping
            "Product": product["title"],
            "Quantity": product["quantity"],
            "Price": product["price"]
        })

df = pd.DataFrame(rows)
print("✅ Data fetched.")

# ===== Step 2: Transform =====
print("🔄 Cleaning & transforming data...")
df["Revenue"] = df["Quantity"] * df["Price"]

sales_by_region = df.groupby("Region")["Revenue"].sum().reset_index()
top_products = df.groupby("Product")["Revenue"].sum().reset_index().sort_values(by="Revenue", ascending=False).head(5)

# Dummy monthly trend
df["Month"] = pd.to_datetime(df["Date"]).dt.to_period("M")
monthly_sales = df.groupby("Month")["Revenue"].sum().reset_index()

# ===== Step 3: Save Excel =====
print("💾 Saving Excel report...")
excel_path = "sales_report.xlsx"
with pd.ExcelWriter(excel_path) as writer:
    df.to_excel(writer, sheet_name="Raw Data", index=False)
    sales_by_region.to_excel(writer, sheet_name="Sales by Region", index=False)
    top_products.to_excel(writer, sheet_name="Top Products", index=False)
    monthly_sales.to_excel(writer, sheet_name="Monthly Sales", index=False)

# ===== Step 4: Generate Charts =====
print("📊 Creating charts...")
os.makedirs("charts", exist_ok=True)

plt.figure()
plt.bar(sales_by_region["Region"], sales_by_region["Revenue"])
plt.title("Sales by Region")
plt.savefig("charts/sales_by_region.png")

plt.figure()
plt.bar(top_products["Product"], top_products["Revenue"], color="orange")
plt.title("Top 5 Products by Revenue")
plt.savefig("charts/top_products.png")

plt.figure()
plt.plot(monthly_sales["Month"].astype(str), monthly_sales["Revenue"], marker="o")
plt.title("Monthly Sales Trend")
plt.savefig("charts/monthly_sales.png")

# ===== Step 5: PDF Report =====
print("📄 Generating PDF report...")
pdf_path = "sales_report.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=A4)
styles = getSampleStyleSheet()
elements = []

elements.append(Paragraph("Sales Report", styles["Title"]))
elements.append(Spacer(1, 12))

# Tables
elements.append(Paragraph("Sales by Region", styles["Heading2"]))
table_data = [sales_by_region.columns.tolist()] + sales_by_region.values.tolist()
elements.append(Table(table_data))
elements.append(Spacer(1, 12))

elements.append(Paragraph("Top 5 Products", styles["Heading2"]))
table_data = [top_products.columns.tolist()] + top_products.values.tolist()
elements.append(Table(table_data))
elements.append(Spacer(1, 12))

# Charts in PDF
elements.append(Paragraph("Charts", styles["Heading2"]))
for chart in ["sales_by_region.png", "top_products.png", "monthly_sales.png"]:
    elements.append(RLImage(f"charts/{chart}", width=400, height=200))
    elements.append(Spacer(1, 12))

doc.build(elements)

print(f"✅ ETL and reporting completed. Files saved:\n- {excel_path}\n- {pdf_path}\n- charts/")
import os

# Path where reports are saved
output_dir = os.path.join(os.path.dirname(__file__), "reports")

# Open PDF report
pdf_path = os.path.join(output_dir, "sales_report.pdf")
if os.path.exists(pdf_path):
    os.startfile(pdf_path)

# Open Excel report
excel_path = os.path.join(output_dir, "sales_report.xlsx")
if os.path.exists(excel_path):
    os.startfile(excel_path)

# Open charts folder
charts_path = os.path.join(output_dir, "charts")
if os.path.exists(charts_path):
    os.startfile(charts_path)

