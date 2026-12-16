# Satış Tahmin Sistemi

PostgreSQL ve Makine Öğrenmesi Destekli Satış Tahmini

## Proje Hakkında

Bu projede geçmiş satış verilerini kullanarak gelecek 7 günün satışlarını tahmin eden bir sistem geliştirdim. Projeyi Python ve PostgreSQL kullanarak hazırladım. Tahmin işlemlerinde Random Forest Regressor algoritmasını kullandım.

Ayrıca sisteme Flask ile REST API, Swagger ile API dokümantasyonu ve Docker ile konteyner desteği ekledim.

## Kullandığım Teknolojiler

- Python
- PostgreSQL
- pgAdmin
- Pandas
- Scikit-learn
- Streamlit
- Plotly
- Joblib
- Flask
- Swagger UI
- Postman
- Docker
- Docker Compose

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
- Flask kullanarak REST API geliştirdim.
- Swagger ile API endpointlerini dokümante ettim.
- Postman ile API isteklerini test ettim.
- Docker ve Docker Compose ile uygulamayı konteyner ortamında çalıştırdım.

## Model Performansı

| Metrik | Sonuç |
|---|---:|
| MAE | 117.2291 |
| RMSE | 419.9417 |
| R² | 0.9048 |

Modeli eğitirken verileri %80 eğitim ve %20 test olacak şekilde ayırdım.

## API Endpointleri

Flask kullanarak üç GET endpointi oluşturdum.

| Metot | Endpoint | Açıklama |
|---|---|---|
| GET | `/` | API durumunu kontrol eder. |
| GET | `/api/sales/count` | Toplam satış kayıt sayısını getirir. |
| GET | `/api/sales/predictions` | İlk 100 satış tahminini getirir. |

### Swagger

API dokümantasyonuna aşağıdaki adresten ulaşılabilir:

`http://localhost:5000/swagger`

### Postman

API endpointlerini Postman üzerinden GET istekleri göndererek test ettim. İsteklerin başarılı sonuçlarını ve JSON yanıtlarını kontrol ettim.

## Docker ile Çalıştırma

Projeyi Docker ortamında çalıştırmak için öncelikle Docker Desktop uygulamasını başlattım.

Proje klasöründe aşağıdaki komutları kullandım:

```bash
docker compose build
docker compose up -d
```

Uygulamalara aşağıdaki adreslerden ulaşılabilir:

- Streamlit: `http://localhost:8501`
- Flask API: `http://localhost:5000`
- Swagger: `http://localhost:5000/swagger`

Docker konteynerlerini durdurmak için:

```bash
docker compose down
```

Not: Docker içerisindeki uygulamalar, bilgisayarda çalışan PostgreSQL veritabanına bağlanmaktadır.

## Kurulum ve Yerel Çalıştırma

1. Projeyi GitHub üzerinden bilgisayara indirdim.
2. Gerekli Python paketlerini yükledim:

```bash
python -m pip install -r requirements.txt
```

3. PostgreSQL bağlantı bilgilerini `.env` dosyasına ekledim.
4. Kaggle veri setinden indirdiğim `train.csv` dosyasını `data` klasörüne yerleştirdim.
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

8. Streamlit uygulamasını başlatmak için:

```bash
python -m streamlit run app.py
```

9. Flask API uygulamasını başlatmak için:

```bash
python -m src.api
```

## Proje Klasör Yapısı

```text
SatisTahminSistemi/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── README.md
│
└── src/
    ├── api.py
    ├── data_seed.py
    ├── database.py
    ├── preprocess.py
    ├── train_model.py
    └── predict.py
```

## Geliştirici

GitHub Kullanıcı Adı: sevdecamlica

## Proje Deposu

https://github.com/sevdecamlica/SatisTahminSistemi
