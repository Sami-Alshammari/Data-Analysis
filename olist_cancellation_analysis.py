import pandas as pd
import matplotlib.pyplot as plt

# ========= LOAD =========
customers = pd.read_csv("olist_customers_dataset.csv")
orders = pd.read_csv("olist_orders_dataset.csv")
items = pd.read_csv("olist_order_items_dataset.csv")
payments = pd.read_csv("olist_order_payments_dataset.csv")
reviews = pd.read_csv("olist_order_reviews_dataset.csv")
products = pd.read_csv("olist_products_dataset.csv")

# ========= CLEAN =========
date_cols = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]
for c in date_cols:
    orders[c] = pd.to_datetime(orders[c], errors="coerce")

customers = customers[["customer_id","customer_unique_id","customer_city","customer_state"]]

orders = orders[[
    "order_id","customer_id","order_status",
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]]

orders["delivery_time_days"] = (
    orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]
).dt.days

orders["is_late"] = (
    orders["order_delivered_customer_date"] > orders["order_estimated_delivery_date"]
).astype(int)

# ========= MERGE =========
df = orders.merge(customers, on="customer_id", how="left")
df = df.merge(items[["order_id","product_id","price"]], on="order_id", how="left")
df = df.merge(payments.groupby("order_id")["payment_value"].sum().reset_index(),
              on="order_id", how="left")
df = df.merge(reviews[["order_id","review_score"]], on="order_id", how="left")
df = df.merge(products[["product_id","product_category_name"]], on="product_id", how="left")

# ========= CANCEL FLAG =========
cancel_states = ["canceled","returned"]
df["is_cancel_or_return"] = df["order_status"].isin(cancel_states).astype(int)

# ========= CORR ANALYSIS =========
num = ["price","payment_value","delivery_time_days","is_late","is_cancel_or_return"]
print(df[num].corr()["is_cancel_or_return"].sort_values(ascending=False))

# ========= GROUPBY NUMBERS =========
tmp = df.merge(payments, on="order_id", how="left")
print("\nCancel ratio by payment type:")
print(tmp.groupby("payment_type")["is_cancel_or_return"].mean())

print("\nTop cancel ratio by category:")
print(df.groupby("product_category_name")["is_cancel_or_return"].mean().sort_values(ascending=False).head(10))

print("\nLate vs cancel:")
print(df.groupby("is_late")["is_cancel_or_return"].mean())

# ========= PLOTS =========
cancel_by_pay = tmp.groupby("payment_type")["is_cancel_or_return"].mean().sort_values()
cancel_by_cat = df.groupby("product_category_name")["is_cancel_or_return"].mean().sort_values(ascending=False).head(10)
late_cancel   = df.groupby("is_late")["is_cancel_or_return"].mean()

plt.figure(figsize=(6,4))
cancel_by_pay.plot(kind="bar")
plt.title("Cancel/Return by Payment Type"); plt.ylabel("ratio"); plt.tight_layout()

plt.figure(figsize=(7,4))
cancel_by_cat.plot(kind="bar")
plt.title("Top 10 Categories by Cancel/Return"); plt.ylabel("ratio"); plt.tight_layout()

plt.figure(figsize=(4,4))
late_cancel.plot(kind="bar"); plt.xticks([0,1],["on-time","late"])
plt.title("Cancel/Return by Delay"); plt.ylabel("ratio"); plt.tight_layout()

plt.show()
