# Advanced Sales ETL & Reporting Project

## 📌 Overview
This project is a complete **ETL (Extract, Transform, Load)** and reporting pipeline that:
- **Extracts** sales data from a public API (`https://dummyjson.com/carts`)
- **Transforms** the data (calculates revenue, aggregates by region/product/month)
- **Loads** the cleaned data into:
  - Excel report (`.xlsx`)
  - PDF report (`.pdf`)
  - PNG chart images
- **Automatically opens** the generated reports and charts folder after execution.

---

## 🛠 Features
- API data extraction
- Data cleaning and transformation with **Pandas**
- Excel export with multiple sheets
- Visualizations using **Matplotlib**
- PDF report generation with **ReportLab**
- Automatic opening of generated files (Windows only)

---

## 📂 Project Structure
advanced_sales_etl/
│
├── advanced_etl.py # Main ETL script
├── README.md # Project documentation
├── sales_report.xlsx # Generated Excel report
├── sales_report.pdf # Generated PDF report
├── charts/ # Generated chart images
│ ├── sales_by_region.png
│ ├── top_products.png
│ └── monthly_sales.png
└── requirements.txt # Python dependencies

---

## ⚙️ Installation
1. **Clone or Download** this repository into your local machine.
2. Install dependencies:
```bash
pip install -r requirements.txt

# Run
python advanced_etl.py
