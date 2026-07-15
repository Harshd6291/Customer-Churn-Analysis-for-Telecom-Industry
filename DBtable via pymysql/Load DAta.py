import pandas as pd
from sqlalchemy import create_engine

# 1. CONFIGURE YOUR MYSQL CONNECTION
DB_USER = "root"
DB_PASSWORD ="Harsh" #change it with your password
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "telecom_churn"

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# 2. LOAD AND CLEAN THE CSV
df = pd.read_csv("Telco-Customer-Churn.csv")

# TotalCharges sometimes has blank strings for brand-new customers (tenure=0)
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"] = df["TotalCharges"].fillna(0)

print(f"Loaded {len(df)} rows, {df.shape[1]} columns")
print(df.isnull().sum().sum(), "missing values after cleaning")

# 3. PUSH TO MYSQL
# Assumes the `customers` table already exists (via schema.sql).
# Use if_exists='append' to insert into the existing table.
df.to_sql("customers", con=engine, if_exists="append", index=False)

print("Data successfully loaded into MySQL table `customers`.")

# 4. QUICK SANITY CHECK - READ IT BACK
check = pd.read_sql("SELECT COUNT(*) AS total_rows FROM customers", con=engine)
print(check)