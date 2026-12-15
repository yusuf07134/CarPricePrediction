import psycopg2
from getpass import getpass

try:
    connection = psycopg2.connect(
        host="127.0.0.1",
        database="car_price_db",
        user="postgres",
        password=getpass("PostgreSQL sifreniz: "),
        port=5432
    )

    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM cars;")
    result = cursor.fetchone()

    print("Veritabani baglantisi basarili!")
    print("Toplam arac sayisi:", result[0])

    cursor.close()
    connection.close()

except Exception as error:
    print("Baglanti hatasi:", error)