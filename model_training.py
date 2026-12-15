import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Temizlenmis verileri oku
df = pd.read_csv("cleaned_cars.csv")

# 2. Bagimli ve bagimsiz degiskenleri belirle
X = df.drop(columns=["selling_price"])
y = df["selling_price"]

# 3. Kategorik ve sayisal sutunlar
categorical_columns = [
    "name",
    "fuel",
    "seller_type",
    "transmission",
    "owner"
]

numerical_columns = [
    "year",
    "km_driven"
]

# 4. Kategorik verileri sayisal verilere donustur
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"),
         categorical_columns),
        ("num", "passthrough", numerical_columns)
    ]
)

# 5. Egitim ve test verilerini ayir
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# 6. Makine ogrenmesi modelleri
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

best_model = None
best_score = float("-inf")
best_name = ""

# 7. Modelleri egit ve karsilastir
for name, model in models.items():

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    print(f"\n--- {name} ---")
    print(f"MAE: {mae:.2f}")
    print(f"R2 Score: {r2:.4f}")

    if r2 > best_score:
        best_score = r2
        best_model = pipeline
        best_name = name

# 8. En basarili modeli kaydet
joblib.dump(best_model, "car_price_model.pkl")

print("\nEn basarili model:", best_name)
print("En iyi R2 skoru:", round(best_score, 4))
print("Model basariyla kaydedildi!")