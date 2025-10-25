import pandas as pd
import matplotlib.pyplot as plt
#---------
"""This dataset contains real transactional data from Olist, 
a large Brazilian e-commerce marketplace that connects small sellers to 
customers across Brazil. The data tracks the full order lifecycle — from purchase 
to delivery — including customer information, product details, payment info, 
delivery performance, and customer reviews."""
# read files 
orders   = pd.read_csv("olist_orders_dataset.csv")
items    = pd.read_csv("olist_order_items_dataset.csv")
payments = pd.read_csv("olist_order_payments_dataset.csv")
reviews  = pd.read_csv("olist_order_reviews_dataset.csv")
products = pd.read_csv("olist_products_dataset.csv")
customers= pd.read_csv("olist_customers_dataset.csv")

# orders
orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"], errors="coerce")
orders["order_month"] = orders["order_purchase_timestamp"].dt.to_period("M")

# 1) a Pie (excluding delivered to learn the reason for non-delivery ) 
status_counts = orders["order_status"].value_counts()
if "delivered" in status_counts.index:
    status_counts = status_counts.drop("delivered")

status_counts.plot(kind="pie", figsize=(6,6), autopct="%1.1f%%", title="Order Status (excluding delivered)")
plt.ylabel("")
plt.tight_layout()
plt.show()

# 2) delivery_time histogram 
if "order_delivered_customer_date" in orders and "order_purchase_timestamp" in orders:
    orders["delivery_days"] = (
        pd.to_datetime(orders["order_delivered_customer_date"], errors="coerce") -
        pd.to_datetime(orders["order_purchase_timestamp"], errors="coerce")
    ).dt.days
    
    ax = orders["delivery_days"].dropna().plot(kind="hist", bins=30, figsize=(6,4), title="Delivery Time (in days)")
    plt.xlim(0,60)
    plt.tight_layout(); plt.show()

# 3) monthly orders
orders["order_month"].value_counts().sort_index().plot(kind="bar", figsize=(8,4), title="Orders per Month")
plt.tight_layout(); plt.show()

# Payments 
valid_pay = payments[payments["payment_type"] != "not_defined"]

valid_pay["payment_type"].value_counts().head(10).plot(kind="pie", figsize=(5,5), autopct="%1.1f%%", title="Payment Type (Top)")
plt.ylabel(""); plt.tight_layout(); plt.show()

payments["payment_value"].plot(kind="hist", bins=30, figsize=(6,4), title="Payment Value Distribution")
plt.tight_layout(); plt.show()

# Reviews 
reviews["review_score"].value_counts().plot(kind="bar", figsize=(6,4), title="Review Score Counts")
plt.tight_layout(); plt.show()

# Products
products["product_category_name"].value_counts().head(10).plot(kind="bar", figsize=(7,4), title="Top 10 Product Categories")
plt.tight_layout(); plt.show()

# Customers 
customers["customer_state"].value_counts().head(10).plot(kind="pie", figsize=(5,5), autopct="%1.1f%%", title="Customer States (Top)")
plt.ylabel(""); plt.tight_layout(); plt.show()
