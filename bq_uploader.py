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
        Carga directamente la lista de diccionarios a BigQuery usando la API de Streaming.
        """
        if not data:
            print("La lista de datos está vacía. No se realizará la carga.")
            return

        print(f"Iniciando la inserción de {len(data)} filas a BigQuery (Streaming)...")

        try:
            # --- Inserción en Streaming ---
            # Se usa la lista de diccionarios 'data' directamente.
            errors = self.client.insert_rows_json(
                self.table_id,
                data, 
                # Si tienes un esquema (SchemaField) definido, puedes pasarlo aquí:
                # schema=schema 
            )

            if errors:
                print("❌ Errores encontrados durante la inserción:")
                for error in errors:
                    # Los errores de streaming dan detalles por fila
                    print(error)
            else:
                print("🎉 Inserción completada sin errores.")

        except Exception as err:
            # Esta línea necesita estar indentada dentro del bloque except
            print(f"Error al cargar datos a BigQuery: {err}")

