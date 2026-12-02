# Satış Tahmin Sistemi

PostgreSQL ve Makine Öğrenmesi Destekli Satış Tahmini

## Proje Hakkında

Bu projede, geçmiş satış verilerinden yararlanarak gelecek 7 gün için satış tahmini yapılması amaçlanmıştır. Projeyi geliştirirken PostgreSQL veritabanı ve Python kullanılmıştır. Tahmin işlemleri için Random Forest Regressor algoritması tercih edilmiştir.

## Kullanılan Teknolojiler

- Python
- PostgreSQL
- pgAdmin
- Pandas
- Scikit-learn
- Streamlit
- Plotly
- Joblib

## Veri Seti

Projede Kaggle üzerinden alınan Store Sales – Time Series Forecasting veri seti kullanılmıştır.

Veriler PostgreSQL veritabanına aktarılmıştır. Makine öğrenmesi işlemlerinde veriler doğrudan veritabanından alınarak kullanılmıştır.

## Proje Özellikleri

- Satış verilerinin PostgreSQL veritabanında saklanması
- Verilerin makine öğrenmesi için hazırlanması
- Random Forest Regressor algoritması ile model eğitimi yapılması
- Model sonuçlarının MAE, RMSE ve R² değerleriyle değerlendirilmesi
- Gelecek 7 gün için satış tahminleri oluşturulması
- Tahmin sonuçlarının PostgreSQL veritabanına kaydedilmesi
- Streamlit üzerinden grafik ve tablolarla sonuçların gösterilmesi
- Mağaza ve ürün gruplarına göre filtreleme yapılması

## Model Performansı

| Metrik | Sonuç |
|---|---:|
| MAE | 117.2291 |
| RMSE | 419.9417 |
| R² | 0.9048 |

Model eğitilirken veriler %80 eğitim ve %20 test olacak şekilde ayrılmıştır.

## Proje Klasör Yapısı

```text
SatisTahminSistemi/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── train.csv
│
├── models/
│   └── sales_model.pkl
│
└── src/
    ├── data_seed.py
    ├── database.py
    ├── preprocess.py
    ├── train_model.py
    └── predict.py
```

## Kurulum ve Çalıştırma

1. Proje bilgisayara indirilir.
2. Gerekli Python paketleri yüklenir:

```bash
python -m pip install -r requirements.txt
```

3. PostgreSQL bağlantı bilgileri `.env` dosyasına yazılır.
4. Kaggle veri setindeki `train.csv` dosyası `data` klasörüne yerleştirilir.
5. Verileri veritabanına aktarmak için:

```bash
python -m src.data_seed
```

6. Modeli eğitmek için:

```bash
python -m src.train_model
```

7. Satış tahminlerini oluşturmak için:

```bash
python -m src.predict
```

8. Streamlit uygulamasını çalıştırmak için:

```bash
python -m streamlit run app.py
```

## Geliştirici

GitHub Kullanıcı Adı: sevdecamlica

## Proje Deposu

https://github.com/sevdecamlica/SatisTahminSistemi
