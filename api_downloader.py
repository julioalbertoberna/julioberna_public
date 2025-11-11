import requests
import json

class APIDownloader:
    """
    Clase para conectarse a una API pública y descargar datos.
    """
    def __init__(self, base_url: str):
        self.base_url = base_url
        print(f"Inicializado el descargador para la URL base: {self.base_url}")

    def fetch_data(self, endpoint: str, limit: int) -> list:
        """
        Descarga datos de un endpoint específico, limitando la cantidad.
        
        Args:
            endpoint: La parte de la URL específica (ej. '/posts').
            limit: El número máximo de registros a obtener.

        Returns:
            Una lista de diccionarios (datos JSON).
        """
        full_url = f"{self.base_url}{endpoint}"
        
        params = {}
        # Puedes añadir parámetros de límite aquí si la API lo requiere:
        # if limit:
        #     params['_limit'] = limit 

        try:
            print(f"Conectando a {full_url} para obtener {limit} registros...")
            response = requests.get(full_url, params=params, timeout=10)

            # Comprobación del código de estado HTTP
            response.raise_for_status() 

            data = response.json()

            # Limitación de los datos si la API devuelve más de lo pedido
            data_to_upload = data[:limit]

            print(f"Descarga exitosa. Se obtuvieron {len(data_to_upload)} registros.")
            print(data_to_upload)
            return data_to_upload

        except requests.exceptions.HTTPError as err:
            print(f"Error HTTP al descargar datos: {err}")
            return []
        except requests.exceptions.RequestException as err:
            print(f"Error de conexión/solicitud: {err}")
            return []
        except Exception as err:
            print(f"Error inesperado: {err}")
            return []
