
import os
import psycopg2
from getpass import getpass
import pandas as pd


def get_connection(password=None):

    if password is None:
        password = os.getenv("DB_PASSWORD")

    if password is None:
        password = getpass("PostgreSQL sifreniz: ")

    return psycopg2.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        database=os.getenv("DB_NAME", "car_price_db"),
        user=os.getenv("DB_USER", "postgres"),
        password=password,
        port=int(os.getenv("DB_PORT", "5433"))
    )

def load_cleaned_data(password=None):

    connection = get_connection(password)

    try:
        with connection.cursor() as cursor:

            cursor.execute("""
                SELECT name, year, selling_price,
                       km_driven, fuel, seller_type,
                       transmission, owner
                FROM cars;
            """)

            columns = [desc[0] for desc in cursor.description]

            df = pd.DataFrame(
                cursor.fetchall(),
                columns=columns
            )

    finally:
        connection.close()

    df["selling_price"] = pd.to_numeric(df["selling_price"])

    df = df.drop_duplicates()
    df = df.dropna()
    df = df.reset_index(drop=True)

    return df

def save_prediction(name, year, km_driven, fuel,
                    seller_type, transmission, owner,
                    predicted_price):

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO predictions (
                    name, year, km_driven, fuel,
                    seller_type, transmission, owner,
                    predicted_price
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
            """, (
                name, int(year), int(km_driven), fuel,
                seller_type, transmission, owner,
                float(predicted_price)
            ))

        connection.commit()

    finally:
        connection.close()



if __name__ == "__main__":

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM cars;")
        result = cursor.fetchone()

        print("Veritabani baglantisi basarili!")
        print("Toplam arac sayisi:", result[0])

        cursor.close()
        connection.close()

    except Exception as error:
        print("Baglanti hatasi:", error)
