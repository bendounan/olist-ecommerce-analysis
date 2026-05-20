# Data

Download the Brazilian E-Commerce Public Dataset by Olist from Kaggle:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Unzip and place all CSVs into `data/raw/`:

```
data/raw/
├── olist_orders_dataset.csv
├── olist_customers_dataset.csv
├── olist_order_items_dataset.csv
├── olist_order_payments_dataset.csv
├── olist_order_reviews_dataset.csv
├── olist_products_dataset.csv
└── product_category_name_translation.csv
```

The scripts read from `data/raw/` once the CSVs are there.
