# Azure version using Azure SDK
from azure.storage.blob import BlobServiceClient
import pandas as pd, os, sqlalchemy

conn_str = os.getenv("AZURE_STORAGE_CONNECTION")
service = BlobServiceClient.from_connection_string(conn_str)
container = os.getenv("BLOB_CONTAINER")
synapse_url = os.getenv("SYNAPSE_URL")

for file in ["orders.csv", "customers.csv", "products.csv"]:
    blob = service.get_blob_client(container=container, blob=f"raw/{file}")
    with open(file, "wb") as f:
        f.write(blob.download_blob().readall())

orders = pd.read_csv("orders.csv", parse_dates=["order_date"])
customers = pd.read_csv("customers.csv")
products = pd.read_csv("products.csv")
orders["revenue"] = orders["quantity"] * orders["price"]
df = orders.merge(customers, on="customer_id").merge(products, on="product_id")

engine = sqlalchemy.create_engine(synapse_url)
df.to_sql("fact_sales_synapse", con=engine, if_exists="replace", index=False)
print("✅ Azure ETL complete.")
