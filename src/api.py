from flask import Flask, jsonify
from flask_swagger_ui import get_swaggerui_blueprint
from src.database import get_connection

app = Flask(__name__)

# Swagger ayarlari
SWAGGER_URL = "/swagger"
API_URL = "/static/swagger.json"

swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={"app_name": "Satis Tahmin Sistemi API"}
)

app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)


# Swagger dokumantasyonu
@app.route("/static/swagger.json")
def swagger_json():
    return jsonify({
        "swagger": "2.0",
        "info": {
            "title": "Satis Tahmin Sistemi API",
            "description": "PostgreSQL destekli satis tahmin sistemi API dokumantasyonu",
            "version": "1.0.0"
        },
        "basePath": "/",
        "schemes": ["http"],
        "paths": {
            "/": {
                "get": {
                    "summary": "API durumunu kontrol eder",
                    "responses": {
                        "200": {
                            "description": "API calisiyor"
                        }
                    }
                }
            },
            "/api/sales/count": {
                "get": {
                    "summary": "Toplam satis kayit sayisini getirir",
                    "responses": {
                        "200": {
                            "description": "Satis kayit sayisi"
                        }
                    }
                }
            },
            "/api/sales/predictions": {
                "get": {
                    "summary": "Satis tahminlerini getirir",
                    "responses": {
                        "200": {
                            "description": "Ilk 100 tahmin kaydini getirir"
                        }
                    }
                }
            }
        }
    })


# API ana sayfasi
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Satis Tahmin Sistemi API calisiyor!"
    })


# Toplam satis kayit sayisi
@app.route("/api/sales/count", methods=["GET"])
def sales_count():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM sales_data")
        count = cursor.fetchone()[0]

        cursor.close()

        return jsonify({
            "total_sales_records": count
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if connection:
            connection.close()


# Satis tahminlerini getir
@app.route("/api/sales/predictions", methods=["GET"])
def sales_predictions():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                sale_date,
                store_nbr,
                family,
                predicted_sales
            FROM sales_predictions
            ORDER BY sale_date
            LIMIT 100
        """)

        rows = cursor.fetchall()
        cursor.close()

        predictions = []

        for row in rows:
            predictions.append({
                "sale_date": row[0].isoformat(),
                "store_nbr": row[1],
                "family": row[2],
                "predicted_sales": float(row[3])
            })

        return jsonify({
            "count": len(predictions),
            "predictions": predictions
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False, port=5000)
