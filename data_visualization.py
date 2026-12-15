import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("cleaned_cars.csv")

os.makedirs("graphs", exist_ok=True)

# 1. Arac fiyatlarinin dagilimi
plt.figure(figsize=(10, 6))
sns.histplot(df["selling_price"], bins=50, kde=True)
plt.title("Car Price Distribution")
plt.xlabel("Selling Price")
plt.ylabel("Number of Cars")
plt.tight_layout()
plt.savefig("graphs/price_distribution.png")
plt.close()

# 2. Arac yili ve satis fiyati
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="year", y="selling_price")
plt.title("Car Year vs Selling Price")
plt.tight_layout()
plt.savefig("graphs/year_price.png")
plt.close()

# 3. Kilometre ve satis fiyati
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="km_driven", y="selling_price")
plt.title("Mileage vs Selling Price")
plt.tight_layout()
plt.savefig("graphs/mileage_price.png")
plt.close()

# 4. Yakit turune gore fiyat
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="fuel", y="selling_price")
plt.title("Fuel Type vs Selling Price")
plt.tight_layout()
plt.savefig("graphs/fuel_price.png")
plt.close()

# 5. Vites turune gore fiyat
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="transmission", y="selling_price")
plt.title("Transmission vs Selling Price")
plt.tight_layout()
plt.savefig("graphs/transmission_price.png")
plt.close()

# 6. Korelasyon matrisi
plt.figure(figsize=(8, 6))
numeric_data = df[["year", "selling_price", "km_driven"]]
sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.tight_layout()
plt.savefig("graphs/correlation_matrix.png")
plt.close()

print("Tum grafikler basariyla olusturuldu!")