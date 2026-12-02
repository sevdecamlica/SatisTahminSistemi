
import pandas as pd
from pathlib import Path
from psycopg2.extras import execute_values
from src.database import get_connection


def load_sales_data():

    file_path = Path(__file__).resolve().parent.parent / "data" / "train.csv"

    print("Satış verileri okunuyor...")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        for df in pd.read_csv(file_path, chunksize=50000):

            df = df.rename(columns={"date": "sale_date"})

            df = df[
                ["sale_date", "store_nbr", "family", "sales", "onpromotion"]
            ]

            df = df.astype(object).where(pd.notna(df), None)

            rows = list(df.itertuples(index=False, name=None))

            query = """
    INSERT INTO sales_data
    (sale_date, store_nbr, family, sales, onpromotion)
    VALUES %s
    ON CONFLICT (sale_date, store_nbr, family)
    DO NOTHING
"""

            execute_values(cursor, query, rows, page_size=5000)
            connection.commit()

            print(f"{len(rows)} kayıt aktarıldı.")

        print("Satış verileri başarıyla aktarıldı!")

    except Exception as error:
        connection.rollback()
        print("Hata:", error)

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    load_sales_data()
