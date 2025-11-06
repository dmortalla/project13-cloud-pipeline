import os, pandas as pd, boto3, sqlalchemy

s3 = boto3.client('s3')
bucket = os.getenv("S3_BUCKET")
redshift_url = os.getenv("REDSHIFT_URL")

for f in ["orders.csv", "customers.csv", "products.csv"]:
    s3.download_file(bucket, f"raw/{f}", f"/tmp/{f}")

orders = pd.read_csv("/tmp/orders.csv", parse_dates=["order_date"])
customers = pd.read_csv("/tmp/customers.csv")
products = pd.read_csv("/tmp/products.csv")
orders["revenue"] = orders["quantity"] * orders["price"]

df = orders.merge(customers, on="customer_id").merge(products, on="product_id")
engine = sqlalchemy.create_engine(redshift_url)
df.to_sql("fact_sales_cloud", con=engine, if_exists="replace", index=False)
print("✅ AWS ETL complete.")
