#!/bin/sh
set -e

echo "PostgreSQL baglantisi bekleniyor..."

until python -c "from database import get_connection; c = get_connection(); c.close()" 2>/dev/null
do
    sleep 3
done

echo "PostgreSQL baglantisi hazir."

if [ ! -f optimized_car_price_model.pkl ]; then
    echo "Model egitimi baslatiliyor..."
    python model_optimization.py
fi

echo "Streamlit uygulamasi baslatiliyor..."

exec streamlit run app.py --server.address=0.0.0.0
