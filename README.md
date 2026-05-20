# Olist Brazilian E-Commerce Analytics

Analysis of the public Olist e-commerce dataset (around 100,000 real orders): customer segmentation, delivery performance and satisfaction analysis, implemented in both Python and SQL.

The goal is to take real multi-table data, join it into a clean analytical base, and turn it into business insights: RFM segmentation, delivery KPIs and NPS-style satisfaction.

## Dataset

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Nine related tables (orders, customers, items, payments, reviews, products, sellers, geolocation, category translation), roughly 100k orders between 2016 and 2018. See [data/README.md](data/README.md) for the download steps.

## Key findings

- 96,478 delivered orders, median delivery time of 10 days, 91.9% on-time delivery rate.
- Delivery quality drives satisfaction: on-time orders score 4.29/5 on average against 2.57/5 when late.
- NPS-style score of 62 (77% promoters, 15% detractors).
- RFM segmentation isolates around 15,000 Champions (average basket near 292 euros) from a large base of hibernating and at-risk customers.
- Clear regional gaps: Sao Paulo delivers in a median of 7 days (94% on-time) against 16 days for Bahia.

## Project structure

```
olist-ecommerce-analysis/
├── data/
│   ├── raw/              # Kaggle CSVs
│   └── README.md
├── sql/
│   ├── 01_revenue_by_category.sql
│   ├── 02_delivery_performance.sql
│   └── 03_rfm_segmentation.sql
├── src/
│   ├── config.py
│   ├── load_data.py
│   ├── rfm_segmentation.py
│   ├── delivery_analysis.py
│   └── nps_reviews.py
├── outputs/
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and run

```bash
git clone https://github.com/<your-username>/olist-ecommerce-analysis.git
cd olist-ecommerce-analysis
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Place the Kaggle CSVs in data/raw/ (see data/README.md), then:
cd src
python load_data.py
python rfm_segmentation.py
python delivery_analysis.py
python nps_reviews.py
```

## Analyses

| Analysis | Question | Method |
|----------|----------|--------|
| RFM segmentation | Who are the best customers and who is at risk? | Recency/Frequency/Monetary quartile scoring and segment labels |
| Delivery performance | How fast and how reliable is delivery? | Lead-time computation, on-time rate, breakdown by state |
| Satisfaction / NPS | What drives customer satisfaction? | Review-score buckets, NPS-style score, link with delivery |

The same logic is also written in pure SQL (`sql/`) using CTEs, window functions (NTILE) and conditional aggregation.

## Tech

Python, Pandas, NumPy, Matplotlib, SQL (CTEs, window functions).

## Author

Abderrezzak Bendounan, Data Analyst / Data Scientist.
[LinkedIn](https://www.linkedin.com/in/abderrezzak-bendounan/) - abderrezzakbendounan@gmail.com
