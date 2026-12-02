
import os
import joblib

from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from src.preprocess import prepare_data


def train_model():

    print("Veriler hazırlanıyor...")

    df = prepare_data()

    # Hedef değişken
    y = df["sales"]

    # Giriş değişkenleri
    X = df.drop(
        columns=["sales", "sale_date"]
    )

    # Tarih bazında eğitim ve test ayrımı
    dates = sorted(
        df["sale_date"].unique()
    )

    split_index = int(
        len(dates) * 0.8
    )

    if split_index == 0 or split_index == len(dates):
        raise ValueError(
            "Eğitim ve test verileri için yeterli tarih bulunamadı."
        )

    train_dates = dates[:split_index]
    test_dates = dates[split_index:]

    train_mask = df["sale_date"].isin(
        train_dates
    )

    test_mask = df["sale_date"].isin(
        test_dates
    )

    X_train = X.loc[train_mask]
    X_test = X.loc[test_mask]

    y_train = y.loc[train_mask]
    y_test = y.loc[test_mask]

    print("Eğitim kayıt sayısı:", len(X_train))
    print("Test kayıt sayısı:", len(X_test))

    print("Model eğitiliyor...")

    # Random Forest modeli
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        random_state=42,
        n_jobs=-1
    )

    model.fit(
        X_train,
        y_train
    )

    print("Tahmin yapılıyor...")

    predictions = model.predict(
        X_test
    )

    # Model performans ölçümleri
    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    print("\n--- MODEL SONUÇLARI ---")

    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("R2:", round(r2, 4))

    # Modeli proje klasörüne kaydet
    project_path = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    model_folder = os.path.join(
        project_path,
        "models"
    )

    os.makedirs(
        model_folder,
        exist_ok=True
    )

    model_path = os.path.join(
        model_folder,
        "sales_model.pkl"
    )

    joblib.dump(
        model,
        model_path
    )

    print("\nModel başarıyla kaydedildi!")
    print("Model yolu:", model_path)


if __name__ == "__main__":
    train_model()
