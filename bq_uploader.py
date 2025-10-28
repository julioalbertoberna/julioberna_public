from google.cloud import bigquery
from google.cloud.bigquery import SchemaField
import json

class BigQueryUploader:
    """
    Clase para subir una lista de diccionarios a una tabla de BigQuery.
    """
    def __init__(self, project_id: str, dataset_name: str, table_name: str):
        # El cliente de BigQuery gestiona la autenticación automáticamente
        self.client = bigquery.Client(project=project_id) 
        self.table_id = f"{project_id}.{dataset_name}.{table_name}"
        print(f"Inicializado el cargador para la tabla: {self.table_id}")


    def upload_data(self, data: list):
        """
        Carga una lista de diccionarios como filas JSON a BigQuery.

        Args:
            data: La lista de diccionarios a cargar.
        """
        if not data:
            print("La lista de datos está vacía. No se realizará la carga.")
            return

        # 1. Define el ESQUEMA de BigQuery
        # Asegúrate de que este esquema coincida con la estructura de tus datos
        schema = [
            SchemaField("userId", "INTEGER"),
            SchemaField("id", "INTEGER"),
            SchemaField("title", "STRING"),
            SchemaField("body", "STRING"),
        ]

        # 2. Configura el trabajo de carga (job_config)
        job_config = bigquery.LoadJobConfig(
            schema=schema,
            source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON,
            write_disposition='WRITE_TRUNCATE', # Sobrescribe la tabla si existe.
        )
        
        # Convierte la lista de diccionarios en líneas JSON
        json_data = [json.dumps(row) for row in data]
        
        print(f"Iniciando la carga de {len(data)} filas a BigQuery...")
        
        try:
            # 3. Ejecuta el trabajo de carga
            job = self.client.load_table_from_json(
                json_data,
                self.table_id,
                job_config=job_config,
            )
            
            # 4. Espera a que el trabajo termine
            job.result() 

            print(f"Carga completada. Se cargaron {job.output_rows} filas.")
        
        except Exception as err:
            print(f"Error al cargar datos a BigQuery: {err}")
            # Muestra detalles del error si están disponibles
            if 'job' in locals() and job.errors:
                 print(f"Detalles de errores de BigQuery: {job.errors}")
