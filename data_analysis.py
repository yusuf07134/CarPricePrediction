import pandas as pd
import psycopg2
from getpass import getpass

connection = psycopg2.connect(
    host="127.0.0.1",
    database="car_price_db",
    user="postgres",
    password=getpass("PostgreSQL sifreniz: "),
    port=5432
)

cursor = connection.cursor()
cursor.execute("SELECT * FROM cars;")

columns = [desc[0] for desc in cursor.description]
df = pd.DataFrame(cursor.fetchall(), columns=columns)

cursor.close()
connection.close()

df["selling_price"] = pd.to_numeric(df["selling_price"])

print("\n--- ILK 5 ARAC ---")
print(df.head())

print("\n--- VERI SETI BOYUTU ---")
print(df.shape)

print("\n--- EKSIK VERILER ---")
print(df.isnull().sum())

print("\n--- TEKRAR EDEN KAYITLAR ---")
print(df.drop(columns=["car_id"]).duplicated().sum())

print("\n--- ISTATISTIKSEL BILGILER ---")
print(df.describe())