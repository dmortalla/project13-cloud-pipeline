from google.cloud import storage, bigquery
import pandas as pd, os, io

storage_client = storage.Client()
bucket_name = os.getenv("GCS_BUCKET")
bq_client = bigquery.Client()
dataset_id = os.getenv("BQ_DATASET")

bucket = storage_client.bucket(bucket_name)
blobs = ["orders.csv", "customers.csv", "products.csv"]
dfs = {}

for blob_name in blobs:
    blob = bucket.blob(f"raw/{blob_name}")
    content = blob.download_as_text()
    dfs[blob_name] = pd.read_csv(io.StringIO(content))

orders, customers, products = dfs.values()
orders["revenue"] = orders["quantity"] * orders["price"]
df = orders.merge(customers, on="customer_id").merge(products, on="product_id")

table_id = f"{dataset_id}.fact_sales_bigquery"
bq_client.load_table_from_dataframe(df, table_id).result()
print("✅ GCP ETL complete.")
