
import pandas as pd
from src.database import get_connection


def load_data():
    connection = get_connection()

    query = """
        SELECT
            sale_date,
            store_nbr,
            family,
            sales,
            onpromotion
        FROM sales_data
        ORDER BY sale_date
    """

    df = pd.read_sql_query(query, connection)
    connection.close()

    return df


def prepare_data():
    print("Veriler veritabanından alınıyor...")

    df = load_data()

    print("Veri sayısı:", len(df))

    # Tarih bilgisini düzenle
    df["sale_date"] = pd.to_datetime(df["sale_date"])

    # Tarihten yeni özellikler üret
    df["year"] = df["sale_date"].dt.year
    df["month"] = df["sale_date"].dt.month
    df["day"] = df["sale_date"].dt.day
    df["dayofweek"] = df["sale_date"].dt.dayofweek

    # Eksik değerleri temizle
    df = df.dropna()

    # Kategorik değişkenleri sayısal değerlere dönüştür
    df = pd.get_dummies(df, columns=["family"])

    print("Veriler hazırlandı.")
    print("Hazırlanan veri boyutu:", df.shape)

    return df


if __name__ == "__main__":
    prepare_data()
