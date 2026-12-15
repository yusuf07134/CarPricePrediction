import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from database import load_cleaned_data, save_prediction

# Sayfa ayarlari
st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)

# Veri setini ve modeli yukle
@st.cache_data
def load_data():
   return load_cleaned_data() 

@st.cache_resource
def load_model():
    return joblib.load("optimized_car_price_model.pkl")

df = load_data()
model = load_model()

# Baslik
st.title("🚗 Used Car Price Prediction System")

st.write(
    "Makine öğrenmesi ile ikinci el araç fiyat tahmini."
)

st.divider()

# Genel istatistikler
col1, col2, col3 = st.columns(3)

col1.metric("Toplam Araç", len(df))
col2.metric("Araç Modeli Sayısı", df["name"].nunique())
col3.metric("Algoritma", "Extra Trees")

st.divider()

# Sekmeler
tab1, tab2, tab3 = st.tabs([
    "🚘 Fiyat Tahmini",
    "📊 Veri Analizi",
    "📋 Veri Seti"
])

# FIYAT TAHMINI
with tab1:

    st.header("Araç Bilgilerini Giriniz")

    col1, col2 = st.columns(2)

    with col1:

        name = st.selectbox(
            "Araç marka ve modeli",
            sorted(df["name"].unique())
        )

        year = st.number_input(
            "Üretim yılı",
            min_value=int(df["year"].min()),
            max_value=int(df["year"].max()),
            value=2015,
            step=1
        )

        km_driven = st.number_input(
            "Kilometre",
            min_value=0,
            value=50000,
            step=1000
        )

        fuel = st.selectbox(
            "Yakıt tipi",
            sorted(df["fuel"].unique())
        )

    with col2:

        seller_type = st.selectbox(
            "Satıcı tipi",
            sorted(df["seller_type"].unique())
        )

        transmission = st.selectbox(
            "Vites tipi",
            sorted(df["transmission"].unique())
        )

        owner = st.selectbox(
            "Sahiplik durumu",
            sorted(df["owner"].unique())
        )

    if st.button("🔍 Fiyat Tahmin Et", type="primary"):

        car = pd.DataFrame([{
            "name": name,
            "year": year,
            "km_driven": km_driven,
            "fuel": fuel,
            "seller_type": seller_type,
            "transmission": transmission,
            "owner": owner,
            "brand": name.split()[0]
        }])

        prediction = model.predict(car)[0]
        save_prediction(
        name, year, km_driven, fuel,
        seller_type, transmission, owner,
        prediction
        )

        st.success("Fiyat tahmini tamamlandı!")

        st.metric(
            "Tahmini Araç Fiyatı",
            f"{prediction:,.2f}"
        )

        st.caption(
            "Tahmin, veri setinin orijinal para birimindedir."
        )

        st.info(
            "Bu sonuç makine öğrenmesi modelinin "
            "tahminidir. Gerçek satış fiyatı farklı olabilir."
        )

# VERI ANALIZI
with tab2:

    st.header("Araç Veri Analizi")

    graphs = {
        "Fiyat Dağılımı": "price_distribution.png",
        "Üretim Yılı ve Fiyat": "year_price.png",
        "Kilometre ve Fiyat": "mileage_price.png",
        "Yakıt Tipi ve Fiyat": "fuel_price.png",
        "Vites Tipi ve Fiyat": "transmission_price.png",
        "Korelasyon Matrisi": "correlation_matrix.png"
    }

    for title, filename in graphs.items():

        st.subheader(title)

        path = Path("graphs") / filename

        if path.exists():
            st.image(str(path))
        else:
            st.warning("Grafik bulunamadı.")

# VERI SETI
with tab3:

    st.header("Temizlenmiş Araç Veri Seti")

    st.dataframe(df)

    st.write("Toplam kayıt sayısı:", len(df))

st.divider()

st.caption(
    "Car Price Prediction System | Python, PostgreSQL, "
    "Machine Learning ve Streamlit"
)