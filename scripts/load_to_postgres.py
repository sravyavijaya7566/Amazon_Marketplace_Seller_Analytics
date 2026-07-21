import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

username = "postgres"
password = "Postgresql@7566"
host = "localhost"
port = 5432
database = "amazon_marketplace"

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username=username,
    password=password,
    host=host,
    port=port,
    database=database
)

engine = create_engine(connection_url)

df = pd.read_csv("../data/marketplace_cleaned.csv")

print("Dataset Loaded")
print(df.shape)

df.to_sql(
    "marketplace_sales",
    engine,
    if_exists="replace",
    index=False
)

print("=" * 50)
print("SUCCESS!")
print("Table Created: marketplace_sales")
print("=" * 50)