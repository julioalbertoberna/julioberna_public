# test_operator.py

# Importación necesaria para el cálculo de tiempo
from datetime import datetime
from typing import Any
import logging # Usamos la librería de logging estándar

# Simulamos la clase sin heredar de BaseOperator (para evitar el error)
class TimeDiffOperator:
    """
    Simulación del operador TimeDiff para probar la lógica.
    """
    
    # Mantenemos solo las propiedades y el constructor
    def __init__(self, diff_date: str, task_id: str, **kwargs):
        self.diff_date = diff_date
        self.task_id = task_id
        # Inicializamos un logger estándar para simular self.log
        self.log = logging.getLogger(self.task_id)

    # El método execute contiene la lógica real
    def execute(self, context: Any):
        # Parsear la fecha objetivo
        try:
            target_date = datetime.strptime(self.diff_date, '%Y-%m-%d')
        except ValueError:
            self.log.error(f"Formato de fecha no válido: {self.diff_date}. Se requiere YYYY-MM-DD.")
            raise

        current_date = datetime.now()
        time_difference = current_date - target_date

        self.log.info(f"Tarea '{self.task_id}' ejecutada con éxito!")
        self.log.info(f"La diferencia de tiempo es: {time_difference.days} días.")

# Prueba de la lógica de negocio (Se ejecuta al final del archivo)
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO) # Configura el logging
    
    print("\n--- Ejecutando prueba de TimeDiffOperator ---")
    
    test_op = TimeDiffOperator(
        task_id='simulated_test',
        diff_date='2024-01-01' 
    )
    test_op.execute({}) # Pasamos un diccionario vacío como contexto

    print("--- Prueba completada. ---")
