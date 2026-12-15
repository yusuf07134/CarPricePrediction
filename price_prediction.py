import pandas as pd
import joblib

# Optimize edilmis modeli yukle
model = joblib.load("optimized_car_price_model.pkl")

print("=== ARAC FIYAT TAHMIN SISTEMI ===")

name = input("Arac marka ve modeli: ").strip()
year = int(input("Uretim yili: "))
km_driven = int(input("Kilometre: "))
fuel = input("Yakit tipi: ").strip()
seller_type = input("Satici tipi: ").strip()
transmission = input("Vites tipi: ").strip()
owner = input("Sahiplik durumu: ").strip()

# Marka bilgisini ayir
brand = name.split()[0]

# Arac bilgilerini hazirla
car = pd.DataFrame([{
    "name": name,
    "year": year,
    "km_driven": km_driven,
    "fuel": fuel,
    "seller_type": seller_type,
    "transmission": transmission,
    "owner": owner,
    "brand": brand
}])

# Fiyat tahmini yap
prediction = model.predict(car)

print("\n=== TAHMIN SONUCU ===")
print("Kullanilan algoritma: Extra Trees")
print(f"Tahmini arac fiyati: {prediction[0]:,.2f}")