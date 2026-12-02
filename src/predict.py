
import joblib
import pandas as pd
from pathlib import Path
from psycopg2.extras import execute_values
from src.database import get_connection


def main():
    model_path = Path("models/sales_model.pkl")

    if not model_path.exists():
        raise FileNotFoundError("Model dosyası bulunamadı: models/sales_model.pkl")

    model = joblib.load(model_path)
    print("Model başarıyla yüklendi.")

    conn = get_connection()
    cur = conn.cursor()

    try:
        # Son satış tarihini bul
        cur.execute("SELECT MAX(sale_date) FROM sales_data;")
        last_date = cur.fetchone()[0]

        if last_date is None:
            raise ValueError("sales_data tablosunda satış verisi bulunamadı.")

        print("Son satış tarihi:", last_date)

        # Mağaza ve ürün ailelerine göre son kampanya bilgisi
        cur.execute("""
            SELECT DISTINCT ON (store_nbr, family)
                store_nbr,
                family,
                onpromotion
            FROM sales_data
            ORDER BY store_nbr, family, sale_date DESC;
        """)

        base_df = pd.DataFrame(
            cur.fetchall(),
            columns=["store_nbr", "family", "onpromotion"]
        )

        # Gelecek 7 günün tarihlerini oluştur
        future_dates = pd.date_range(
            start=last_date + pd.Timedelta(days=1),
            periods=7,
            freq="D"
        )

        # Her mağaza ve ürün ailesi için 7 günlük tahmin satırları
        future_df = base_df.assign(key=1).merge(
            pd.DataFrame({"date": future_dates, "key": 1}),
            on="key"
        ).drop(columns=["key"])

        # Tarih özellikleri
        future_df["year"] = future_df["date"].dt.year
        future_df["month"] = future_df["date"].dt.month
        future_df["day"] = future_df["date"].dt.day
        future_df["dayofweek"] = future_df["date"].dt.dayofweek

        # Kategorik değişkenleri dönüştür
        X = pd.get_dummies(
            future_df[[
                "store_nbr",
                "family",
                "onpromotion",
                "year",
                "month",
                "day",
                "dayofweek"
            ]],
            columns=["family"]
        )

        # Eğitimde kullanılan sütunlarla eşleştir
        X = X.reindex(
            columns=model.feature_names_in_,
            fill_value=0
        )

        # Tahminleri üret
        predictions = model.predict(X).clip(0)

        future_df["predicted_sales"] = predictions

        # Veritabanına kaydedilecek satırlar
        rows = [
            (
                row.date.date(),
                int(row.store_nbr),
                str(row.family),
                float(row.predicted_sales)
            )
            for row in future_df.itertuples()
        ]

        start_date = future_dates.min().date()
        end_date = future_dates.max().date()

        # Aynı tarih aralığındaki eski tahminleri sil
        cur.execute("""
            DELETE FROM sales_predictions
            WHERE sale_date BETWEEN %s AND %s;
        """, (start_date, end_date))

        # Yeni tahminleri kaydet
        insert_query = """
            INSERT INTO sales_predictions
                (sale_date, store_nbr, family, predicted_sales)
            VALUES %s
            ON CONFLICT (sale_date, store_nbr, family)
            DO UPDATE SET
                predicted_sales = EXCLUDED.predicted_sales,
                created_at = CURRENT_TIMESTAMP;
        """

        execute_values(cur, insert_query, rows)

        conn.commit()

        print("\nTahminler başarıyla veritabanına kaydedildi.")
        print("Tahmin başlangıç tarihi:", start_date)
        print("Tahmin bitiş tarihi:", end_date)
        print("Toplam tahmin sayısı:", len(rows))

        print("\nİlk 15 tahmin:")
        print(
            future_df[
                ["date", "store_nbr", "family", "predicted_sales"]
            ].head(15).to_string(index=False)
        )

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    main()
