# 📈 Business Performance Tracker

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

A comprehensive data analytics tool that ingests advertising campaign data, calculates business KPIs, builds interactive dashboards, and auto-generates actionable insights to improve business performance.

## 🎯 Problem Statement

Digital advertising teams spend hours manually tracking campaign performance across platforms, calculating metrics, and creating reports. This tool automates the entire workflow — from raw data to business insights — enabling data-driven decision making.

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📊 **Interactive Dashboard** | Real-time Streamlit dashboard with KPI cards, charts, and filters |
| 🔢 **KPI Calculation** | Auto-calculates CTR, CPC, CPA, ROAS, Conversion Rate |
| 🧹 **Data Cleaning** | Handles missing values, outliers, duplicates automatically |
| 💡 **Auto Insights** | Generates plain-English insights and recommendations |
| 📈 **Trend Analysis** | Weekly and monthly performance trend tracking |
| 📋 **Report Generation** | Auto-generates markdown business reports |
| 🔍 **Multi-Platform** | Analyzes Google Ads, Meta Ads, and Instagram campaigns |

## 🛠️ Tech Stack

- **Data Processing**: Python, Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn, Plotly
- **Dashboard**: Streamlit
- **Testing**: pytest
- **Version Control**: Git, GitHub

## 📁 Project Structure

```
business-performance-tracker/
├── README.md
├── requirements.txt
├── LICENSE
├── data/
│   ├── raw/
│   │   └── ad_campaigns.csv         # Raw campaign data (500+ rows)
│   ├── cleaned/
│   │   └── ad_campaigns_cleaned.csv  # Processed data
│   └── generate_data.py             # Dataset generation script
├── notebooks/
│   └── analysis.ipynb               # Full EDA notebook
├── src/
│   ├── __init__.py
│   ├── data_loader.py               # Data loading & validation
│   ├── data_cleaner.py              # Data cleaning pipeline
│   ├── kpi_calculator.py            # Business KPI calculations
│   ├── insight_generator.py         # Auto insight generation
│   └── visualizer.py                # Chart creation
├── dashboard/
│   └── app.py                       # Streamlit dashboard
├── reports/
│   └── weekly_report.md             # Auto-generated report
└── tests/
    └── test_kpi_calculator.py       # Unit tests
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/Sourav29-2/business-performance-tracker.git
cd business-performance-tracker

# Install dependencies
pip install -r requirements.txt
```

### Generate Sample Data
```bash
python data/generate_data.py
```

### Run the Dashboard
```bash
streamlit run dashboard/app.py
```

### Run Analysis Notebook
```bash
jupyter notebook notebooks/analysis.ipynb
```

### Run Tests
```bash
python -m pytest tests/ -v
```

## 📊 Dashboard Preview

The interactive dashboard includes:
- **KPI Cards** — Total Revenue, Spend, CTR, ROAS with period-over-period deltas
- **Trend Charts** — Revenue and CTR over time
- **Campaign Comparison** — Side-by-side campaign performance
- **Platform Analysis** — Spend distribution and ROAS by platform
- **Filters** — Date range, platform, campaign, creative type, region
- **Auto Insights** — Data-driven recommendations

## 📈 Key Metrics Tracked

| Metric | Formula | Purpose |
|--------|---------|----------|
| **CTR** | (Clicks ÷ Impressions) × 100 | Ad engagement rate |
| **CPC** | Spend ÷ Clicks | Cost efficiency |
| **CPA** | Spend ÷ Conversions | Customer acquisition cost |
| **ROAS** | Revenue ÷ Spend | Return on ad investment |
| **Conv. Rate** | (Conversions ÷ Clicks) × 100 | Click-to-sale efficiency |

## 🔍 Sample Insights Generated

> "Campaign 'Summer Sale' on Meta Ads achieved the highest ROAS of 4.2x, outperforming the average by 35%. Recommend increasing budget allocation."

> "Instagram Ads CTR dropped 18% week-over-week. Suggest A/B testing new creatives."

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Sourav Kumar**
- GitHub: [@Sourav29-2](https://github.com/Sourav29-2)
- LinkedIn: [Sourav Kumar](https://linkedin.com/in/sk07)

---

⭐ If you found this project helpful, please give it a star!
