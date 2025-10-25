# Olist E-commerce Data Analysis

## Project Overview
This project analyzes the **Olist E-commerce dataset**, a large Brazilian marketplace connecting small sellers to customers across Brazil. The dataset includes detailed information about orders, products, payments, deliveries, and customer reviews.

The project contains two main analysis scripts:

1. **Overview Analysis (`olist_overview_analysis.py`)**  
   - Provides a **high-level exploration** of the dataset.  
   - Visualizes:
     - Order status distribution (excluding delivered orders)  
     - Delivery time histogram  
     - Monthly orders trend  
     - Payment types and payment values  
     - Customer reviews and product categories  
     - Top customer locations  

2. **Cancellation & Delay Analysis (`olist_cancellation_analysis.py`)**  
   - Focuses on **cancellation and return behavior**.  
   - Cleans and merges the data into a single dataframe.  
   - Creates new analytical columns such as:
     - `delivery_time_days` — time taken for delivery  
     - `is_late` — whether the delivery was late  
     - `is_cancel_or_return` — whether an order was canceled or returned  
   - Explores correlations between cancellations and other numerical features.  
   - Analyzes cancellation trends by:
     - Payment type  
     - Product category  
     - Delivery delays  
   - Generates bar charts to visualize key findings.

## Dataset
The project uses the following CSV files from the Olist dataset:

- `olist_customers_dataset.csv`
- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_order_reviews_dataset.csv`
- `olist_products_dataset.csv`

The dataset tracks the **full order lifecycle** from purchase to delivery, including customer information, product details, payment info, delivery performance, and customer reviews.

## Requirements
- Python 3.8+
- Libraries:
  - pandas
  - matplotlib
