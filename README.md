# Satış Tahmin Sistemi

PostgreSQL ve Makine Öğrenmesi Destekli Satış Tahmini

## Proje Hakkında

Bu projede, geçmiş satış verilerini kullanarak gelecek 7 günün satışlarını tahmin eden bir sistem geliştirdim. Projeyi Python ve PostgreSQL kullanarak hazırladım. Tahmin işlemlerinde Random Forest Regressor algoritmasını kullandım.

## Kullandığım Teknolojiler

- Python
- PostgreSQL
- pgAdmin
- Pandas
- Scikit-learn
- Streamlit
- Plotly
- Joblib

## Veri Seti

Projemde Kaggle üzerinden aldığım Store Sales – Time Series Forecasting veri setini kullandım.

Verileri PostgreSQL veritabanına aktardım. Makine öğrenmesi işlemlerinde verileri doğrudan veritabanından çektim ve model eğitiminde kullandım.

## Proje Özellikleri

- Satış verilerini PostgreSQL veritabanında sakladım.
- Verileri makine öğrenmesi için hazırladım.
- Random Forest Regressor algoritması ile model eğittim.
- Model performansını MAE, RMSE ve R² değerleriyle değerlendirdim.
- Gelecek 7 gün için satış tahminleri oluşturdum.
- Tahmin sonuçlarını PostgreSQL veritabanına kaydettim.
- Streamlit kullanarak sonuçları grafik ve tablolarla gösterdim.
- Mağaza ve ürün gruplarına göre filtreleme özelliği ekledim.

## Model Performansı

| Metrik | Sonuç |
|---|---:|
| MAE | 117.2291 |
| RMSE | 419.9417 |
| R² | 0.9048 |

Modeli eğitirken verileri %80 eğitim ve %20 test olacak şekilde ayırdım.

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

Projeyi başka bir bilgisayarda çalıştırmak için aşağıdaki adımları izledim:

1. Projeyi GitHub üzerinden bilgisayara indirdim.
2. Gerekli Python paketlerini yükledim:

```bash
python -m pip install -r requirements.txt
```

3. PostgreSQL bağlantı bilgilerini `.env` dosyasına ekledim.
4. Kaggle veri setinden indirdiğim `train.csv` dosyasını `data` klasörüne yerleştirdim.
5. Verileri veritabanına aktarmak için şu komutu kullandım:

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

8. Streamlit uygulamasını başlatmak için:

```bash
python -m streamlit run app.py
```

## Geliştirici

GitHub Kullanıcı Adı: sevdecamlica

## Proje Deposu

https://github.com/sevdecamlica/SatisTahminSistemi