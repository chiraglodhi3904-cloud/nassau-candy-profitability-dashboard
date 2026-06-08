# 🍫 Nassau Candy Product Profitability Dashboard

An interactive Streamlit dashboard built to analyze product-level profitability, margin performance, revenue concentration, division performance, and business risks within Nassau Candy's product portfolio.

This project combines data analysis, business intelligence, and interactive visualization to identify high-performing products, hidden opportunities, profitability drivers, and margin risks.

---

## 🚀 Project Overview

The objective of this project is to answer key business questions:

- Which products generate the highest revenue?
- Which products contribute the most profit?
- What products drive 80% of company revenue and profit?
- Which divisions perform best?
- Which regions generate the highest profitability?
- Which products carry margin risk?
- Where are the hidden growth opportunities?

The dashboard transforms raw transactional data into actionable management insights.

---

## 📊 Dashboard Modules

### 1️⃣ Executive Overview

Provides a high-level summary of business performance.

Features:

- Revenue KPI
- Profit KPI
- Average Margin %
- Units Sold
- Business Health Score
- Revenue vs Profit by Division
- Regional Profitability
- Executive Insights

---

### 2️⃣ Product Analytics

Deep analysis of individual products.

Features:

- Top Revenue Products
- Top Profit Products
- Revenue vs Profit Bubble Analysis
- Product Leaderboard
- Hidden Opportunity Detection
- Product Performance Comparison

---

### 3️⃣ Division & Region Analysis

Analyzes performance across business divisions and geographical regions.

Features:

- Revenue by Division
- Profit by Division
- Margin Comparison
- Regional Profitability
- Division Performance Table
- Management Insights

---

### 4️⃣ Pareto Analysis (80/20 Rule)

Identifies products responsible for the majority of business results.

Features:

- Revenue Pareto Chart
- Profit Pareto Chart
- Products Generating 80% Revenue
- Products Generating 80% Profit
- Concentration Risk Assessment
- Strategic Insights

---

### 5️⃣ Margin Risk Analysis

Detects products that threaten profitability.

Features:

- High-Risk Products
- Lowest Margin Products
- Cost vs Revenue Analysis
- Repricing Candidates
- Strategic Recommendations

---

## 📈 Key Business Findings

### Revenue Concentration

Only four products contribute approximately 80% of total company revenue.

### Profit Concentration

A small number of products drive the majority of overall profitability.

### Division Performance

Chocolate Division dominates both revenue and profit generation.

### Regional Performance

Pacific Region contributes the highest profit among all regions.

### Margin Risks

Kazookles shows the lowest profitability margin and requires immediate review.

### Hidden Opportunities

Hair Toffee and Everlasting Gobstopper demonstrate strong margin performance despite lower sales volumes.

---

## 🛠️ Technology Stack

- Python
- Streamlit
- Pandas
- NumPy
- Plotly Express
- Plotly Graph Objects

---

## 📂 Project Structure

```text
Nassau-Candy-Dashboard/
│
├── app.py
│
├── pages/
│   ├── 1_Executive_Overview.py
│   ├── 2_Data_Analytics.py
│   ├── 3_Division_Analysis.py
│   ├── 4_Pareto_Analysis.py
│   └── 5_Margin_Risk.py
│
├── data/
│   └── feature_engineered_nassau.csv
│
├── screenshots/
│
├── requirements.txt
│
└── README.md
```

---

## ▶️ Run Locally

Clone the repository:

```bash
git clone <repository-url>
```

Move into project directory:

```bash
cd Nassau-Candy-Dashboard
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run dashboard:

```bash
streamlit run app.py
```

---

## 📸 Dashboard Screenshots

### Dashboard Home

![Home](screenshots/home.png)

### Executive Overview

![Executive Overview](screenshots/executive_overview.png)

### Product Analytics

![Product Analytics](screenshots/product_analytics.png)

### Division Analysis

![Division Analysis](screenshots/division_analysis.png)

### Pareto Analysis

![Pareto Analysis](screenshots/pareto_analysis.png)

### Margin Risk Analysis

![Margin Risk](screenshots/margin_risk.png)

---

## 🎯 Business Value

This dashboard enables decision-makers to:

- Identify revenue drivers
- Detect profitability risks
- Understand business concentration
- Improve pricing decisions
- Allocate resources effectively
- Discover hidden growth opportunities

---

## 👨‍💻 Author

**Chirag Verma**

Machine Learning & Data Analytics Project

Built using Python, Streamlit, and Plotly.
