import pandas as pd
import joblib
from database import load_cleaned_data

from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Verileri dogrudan PostgreSQL veritabanindan cek
df = load_cleaned_data()

print("PostgreSQL'den alinan temiz kayit sayisi:", len(df))

# Bagimli ve bagimsiz degiskenler
X = df.drop(columns=["selling_price"])
y = df["selling_price"]

# Kategorik ve sayisal degiskenler
categorical_features = [
    "name",
    "fuel",
    "seller_type",
    "transmission",
    "owner"
]

numerical_features = ["year", "km_driven"]

# Marka bilgisini ayri bir ozellik olarak ekle
X["brand"] = X["name"].str.split().str[0]
categorical_features.append("brand")

# Veri on isleme
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"),
         categorical_features),
        ("num", "passthrough", numerical_features)
    ]
)

# Egitim ve test verilerini ayir
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Karsilastirilacak modeller
models = {
    "Random Forest": RandomForestRegressor(
        random_state=42
    ),
    "Extra Trees": ExtraTreesRegressor(
        random_state=42
    )
}

# Denenecek model parametreleri
parameters = {
    "model__n_estimators": [100, 200, 300],
    "model__max_depth": [None, 15, 25, 35],
    "model__min_samples_split": [2, 5, 10],
    "model__min_samples_leaf": [1, 2, 4],
    "model__max_features": [1.0, 0.5, "sqrt"]
}

best_model = None
best_score = float("-inf")
best_name = ""

for name, model in models.items():

    print(f"\n--- {name} OPTIMIZASYONU ---")

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    search = RandomizedSearchCV(
        pipeline,
        param_distributions=parameters,
        n_iter=10,
        cv=3,
        scoring="r2",
        random_state=42,
        n_jobs=-1,
        verbose=1
    )

    search.fit(X_train, y_train)

    predictions = search.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    print(f"MAE: {mae:.2f}")
    print(f"R2 Score: {r2:.4f}")
    print("En iyi parametreler:", search.best_params_)

    if search.best_score_ > best_score:
        best_score = search.best_score_
        best_model = search.best_estimator_
        best_name = name

print("\n=== OPTIMIZASYON SONUCU ===")
print("En basarili model:", best_name)
print(f"En iyi CV R2 skoru: {best_score:.4f}")

joblib.dump(best_model, "optimized_car_price_model.pkl")

print("Optimize edilmis model kaydedildi!")