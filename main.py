from api_downloader import APIDownloader
from bq_uploader import BigQueryUploader

# --- CONFIGURACIÓN ---
# API
API_BASE_URL = "https://jsonplaceholder.typicode.com"
API_ENDPOINT = "/posts"
RECORD_LIMIT = 100 # El límite requerido

# BigQuery (¡CAMBIA ESTOS VALORES!)
BQ_PROJECT_ID = "tu-proyecto-de-gcp-id" 
BQ_DATASET = "etl_dataset"
BQ_TABLE = "api_posts_data"
# ---------------------


if __name__ == "__main__":
    
    # 1. DESCARGA DE DATOS DE LA API
    downloader = APIDownloader(API_BASE_URL)
    data_to_upload = downloader.fetch_data(API_ENDPOINT, RECORD_LIMIT)
    
    if data_to_upload:
        # 2. SUBIDA DE DATOS A BIGQUERY
        uploader = BigQueryUploader(BQ_PROJECT_ID, BQ_DATASET, BQ_TABLE)
        uploader.upload_data(data_to_upload)
    else:
        print("Proceso abortado: No se descargaron datos de la API.")

