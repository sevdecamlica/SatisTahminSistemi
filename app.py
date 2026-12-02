
import streamlit as st
import pandas as pd
import plotly.express as px

from src.database import get_connection

st.set_page_config(
    page_title="Satış Tahmin Sistemi",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Satış Tahmin Sistemi")
st.write("PostgreSQL ve Makine Öğrenmesi Destekli Satış Tahmini")


# Model performans sonuçları
# Son train_model.py çalıştırmasından alınmıştır.
MAE = 117.2291
RMSE = 419.9417
R2 = 0.9048

# Gerçek satış verilerini getir
@st.cache_data(ttl=60)
def get_sales_data():
    connection = get_connection()

    try:
        query = """
            SELECT
                sale_date,
                store_nbr,
                family,
                SUM(sales) AS sales
            FROM sales_data
            GROUP BY sale_date, store_nbr, family
            ORDER BY sale_date
        """

        df = pd.read_sql_query(query, connection)

    finally:
        connection.close()

    return df


# Tahmin verilerini getir
@st.cache_data(ttl=60)
def get_predictions():
    connection = get_connection()

    try:
        query = """
            SELECT
                sale_date,
                store_nbr,
                family,
                predicted_sales
            FROM sales_predictions
            ORDER BY sale_date
        """

        df = pd.read_sql_query(query, connection)

    finally:
        connection.close()

    return df


try:
    # Verileri yükle
    sales = get_sales_data()
    predictions = get_predictions()

    sales["sale_date"] = pd.to_datetime(sales["sale_date"])
    predictions["sale_date"] = pd.to_datetime(
        predictions["sale_date"]
    )

    # Model performansı
    st.subheader("🤖 Model Performansı")

    metric_col1, metric_col2, metric_col3 = st.columns(3)

    metric_col1.metric(
        "MAE",
        f"{MAE:.4f}"
    )

    metric_col2.metric(
        "RMSE",
        f"{RMSE:.4f}"
    )

    metric_col3.metric(
        "R²",
        f"{R2:.3f}"
    )

    st.caption(
        "Model: Random Forest Regressor | "
        "Eğitim-test ayrımı: %80 - %20"
    )

    st.divider()

    # Mağaza ve ürün filtreleri
    st.subheader("🔎 Satış Filtreleri")

    filter_col1, filter_col2 = st.columns(2)

    store_options = sorted(
        sales["store_nbr"].dropna().astype(int).unique().tolist()
    )

    family_options = sorted(
        sales["family"].dropna().unique().tolist()
    )

    with filter_col1:
        selected_store = st.selectbox(
            "Mağaza Seçiniz",
            ["Tüm Mağazalar"] + store_options
        )

    with filter_col2:
        selected_family = st.selectbox(
            "Ürün Ailesi Seçiniz",
            ["Tüm Ürünler"] + family_options
        )

    # Filtreleri uygula
    filtered_sales = sales.copy()
    filtered_predictions = predictions.copy()

    if selected_store != "Tüm Mağazalar":
        filtered_sales = filtered_sales[
            filtered_sales["store_nbr"] == selected_store
        ]

        filtered_predictions = filtered_predictions[
            filtered_predictions["store_nbr"] == selected_store
        ]

    if selected_family != "Tüm Ürünler":
        filtered_sales = filtered_sales[
            filtered_sales["family"] == selected_family
        ]

        filtered_predictions = filtered_predictions[
            filtered_predictions["family"] == selected_family
        ]

    st.divider()

    # Genel bakış
    st.subheader("Genel Bakış")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Satış Verisi Kaydı",
        f"{len(filtered_sales):,}"
    )

    col2.metric(
        "Tahmin Sayısı",
        f"{len(filtered_predictions):,}"
    )

    col3.metric(
        "Toplam Gerçek Satış",
        f"{filtered_sales['sales'].sum():,.2f}"
    )

    st.divider()

    # Gelecek 7 günlük tahminler
    st.subheader("Gelecek 7 Günlük Satış Tahminleri")

    if not filtered_predictions.empty and not filtered_sales.empty:

        last_date = filtered_sales["sale_date"].max()

        future_predictions = filtered_predictions[
            filtered_predictions["sale_date"] > last_date
        ].copy()

        if not future_predictions.empty:

            daily_predictions = (
                future_predictions
                .groupby("sale_date", as_index=False)
                ["predicted_sales"]
                .sum()
            )

            daily_predictions = (
                daily_predictions
                .sort_values("sale_date")
                .head(7)
            )

            # Tahmin grafiği
            fig = px.line(
                daily_predictions,
                x="sale_date",
                y="predicted_sales",
                markers=True,
                title="Gelecek 7 Günlük Satış Tahmini"
            )

            fig.update_layout(
                xaxis_title="Tahmin Tarihi",
                yaxis_title="Tahmini Satış Miktarı"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # Tahmin tablosu
            st.subheader("7 Günlük Tahmin Tablosu")

            table_predictions = daily_predictions.copy()

            table_predictions["sale_date"] = (
                table_predictions["sale_date"]
                .dt.strftime("%d.%m.%Y")
            )

            table_predictions = table_predictions.rename(
                columns={
                    "sale_date": "Tahmin Tarihi",
                    "predicted_sales": "Toplam Satış Tahmini"
                }
            )

            st.dataframe(
                table_predictions,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("Seçilen filtreler için gelecek tahmin bulunamadı.")

    else:
        st.info("Seçilen filtrelere ait satış veya tahmin verisi bulunamadı.")

    st.divider()

    # Gerçek satış grafiği
    st.subheader("Gerçek Satış Grafiği")

    if not filtered_sales.empty:

        daily_sales = (
            filtered_sales
            .groupby("sale_date", as_index=False)["sales"]
            .sum()
        )

        fig2 = px.line(
            daily_sales,
            x="sale_date",
            y="sales",
            title="Günlük Toplam Gerçek Satışlar"
        )

        fig2.update_layout(
            xaxis_title="Satış Tarihi",
            yaxis_title="Toplam Satış"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    else:
        st.info("Gerçek satış verisi bulunamadı.")

except Exception as error:
    st.error(f"Bir hata oluştu: {error}")
    st.info(
        "PostgreSQL bağlantısını ve veritabanı tablolarını kontrol edin."
    )
