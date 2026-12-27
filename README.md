# 📊 Zephyrlink Fibre – Interactive Data Analytics Dashboard

An interactive business intelligence dashboard developed using Python, Streamlit, Pandas and Plotly as part of **Workora Data Analytics – Task 5**.

The dashboard helps business leaders monitor revenue, customer activity and churn performance across different regions, plan categories and months.

## 🌐 Live Dashboard

[Open Zephyrlink Fibre Dashboard](https://zephyrlink-fibre-dashboard-edmkizhyzvjly4g9avdqy9.streamlit.app/)

## 📌 Project Overview

Zephyrlink Fibre is a fictional broadband company created for data analytics practice.

This project transforms customer and billing datasets into an interactive dashboard with business KPIs, filters and visualizations.

## 🎯 Key Features

- Interactive month-range filter.
- Region-wise filtering.
- Plan category filtering.
- Four business KPI cards.
- Monthly revenue trend analysis.
- Revenue comparison by region.
- Churn percentage by plan category.
- Top 10 cities by revenue.
- Interactive charts using Plotly.
- Responsive two-column dashboard layout.

## 📈 Key Performance Indicators

The dashboard includes:

| KPI | Description |
|---|---|
| Total Revenue | Total revenue generated from selected bills |
| Active Users | Distinct customers billed in the final selected month |
| Churn % | Percentage of billed customers who left during the selected months |
| Average Ticket Size | Total revenue divided by the number of bills |

## 📊 Dashboard Visualizations

1. Monthly Revenue Trend – Tracks revenue changes over time.
2. Revenue by Region – Compares revenue across geographical regions.
3. Churn by Plan Category – Identifies customer churn across plan categories.
4. Top 10 Cities by Revenue – Highlights the highest revenue-generating cities.

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Git and GitHub
- Streamlit Community Cloud

## 📂 Project Structure

```text
Zephyrlink-Fibre-Dashboard/
│
├── app.py
├── requirements.txt
├── README.md
│
└── data/
    ├── monthly_bills.csv
    ├── customers.csv
    ├── plans.csv
    ├── cities.csv
    └── README.txt
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jhkamal18/Zephyrlink-Fibre-Dashboard.git
```

### 2. Navigate to the project folder

```bash
cd Zephyrlink-Fibre-Dashboard
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open locally in your browser.

## 🧪 Dashboard Validation

The dashboard was tested using the provided KPI check figures.

**Test Case 1: All Regions and All Categories**

| KPI | Expected Result |
|---|---:|
| Total Revenue | ₹6,58,07,202 |
| Active Users | 7,182 |
| Churn | 13.9% |
| Average Ticket Size | ₹967 |

**Test Case 2: June–November 2026, South Region, Premium Category**

| KPI | Expected Result |
|---|---:|
| Total Revenue | ₹42,56,927 |
| Active Users | 637 |
| Churn | 9.94% |
| Average Ticket Size | ₹1,220.45 |

## 🚀 Deployment

The dashboard is deployed using Streamlit Community Cloud.

**Live Application:**  
https://zephyrlink-fibre-dashboard-edmkizhyzvjly4g9avdqy9.streamlit.app/

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Data loading and data integration.
- Data filtering and transformation using Pandas.
- KPI calculation and business metrics.
- Interactive dashboard development.
- Data visualization using Plotly.
- GitHub version control.
- Cloud deployment using Streamlit Community Cloud.

## 👨‍💻 Author

**Junaid Hasan Kamal**

BCA – Data Analytics

GitHub: [jhkamal18](https://github.com/jhkamal18)

---

*Note: Zephyrlink Fibre is a fictional company, and all project data is synthetic practice data. It does not represent real business performance.*
