from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

# Importaciones de Airflow
from airflow import DAG
from airflow.models.baseoperator import BaseOperator
from airflow.operators.empty import EmptyOperator # Usamos EmptyOperator en lugar de DummyOperator

# =========================================================================
# 1. OPERADOR PERSONALIZADO: TimeDiffOperator (Basado en BaseOperator)
# =========================================================================

class TimeDiffOperator(BaseOperator):
    """
    Calcula y muestra la diferencia de tiempo entre una fecha dada (diff_date) 
    y la fecha de ejecución actual.
    """
    
    # Define 'diff_date' como un campo de plantilla para que pueda ser dinámico
    template_fields = ('diff_date',)
    
    def __init__(self, diff_date: str, **kwargs):
        """
        Args:
            diff_date: Fecha de entrada en formato 'YYYY-MM-DD' para calcular la diferencia.
        """
        super().__init__(**kwargs)
        self.diff_date = diff_date

    def execute(self, context: Any):
        # Parsear la fecha objetivo
        try:
            target_date = datetime.strptime(self.diff_date, '%Y-%m-%d')
        except ValueError:
            self.log.error(f"Formato de fecha no válido: {self.diff_date}. Se requiere YYYY-MM-DD.")
            raise

        current_date = datetime.now()
        time_difference = current_date - target_date

        self.log.info(f"Fecha objetivo (diff_date): {target_date.strftime('%Y-%m-%d')}")
        self.log.info(f"Fecha actual: {current_date.strftime('%Y-%m-%d %H:%M:%S')}")
        self.log.info(f"¡Tarea '{self.task_id}' ejecutada con éxito!")
        self.log.info(f"La diferencia de tiempo es: {time_difference.days} días.")

# =========================================================================
# 2. DEFINICIÓN DEL DAG
# =========================================================================

# Argumentos por defecto requeridos
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(1900, 1, 1), # Fecha de inicio histórica
    'retries': 1,
    'retry_delay': timedelta(seconds=5)
}

# Definición del DAG: se ejecuta cada día a las 3:00 UTC
with DAG(
    dag_id='test',
    default_args=default_args,
    description='DAG de prueba con operador personalizado TimeDiff',
    schedule_interval='0 3 * * *',  # Se ejecuta a las 3:00 AM UTC
    catchup=False,
    tags=['prueba', 'entrenamiento'],
) as dag:

    # 3. Tareas start y end
    start = EmptyOperator(task_id='start')
    end = EmptyOperator(task_id='end')

    # 4. Lista de tareas dummy task_n (usaremos N=10 para el ejemplo)
    N = 10
    tasks_n = {}
    for i in range(1, N + 1):
        task_id = f'task_{i}'
        tasks_n[i] = EmptyOperator(task_id=task_id)

    # Separación de tareas pares e impares para la dependencia
    odd_tasks = [tasks_n[i] for i in range(1, N + 1) if i % 2 != 0]
    even_tasks = [tasks_n[i] for i in range(1, N + 1) if i % 2 == 0]

    # 5. Tarea con el nuevo operador TimeDiff
    calculate_diff = TimeDiffOperator(
        task_id='calculate_time_difference',
        diff_date='2023-07-20',  # Fecha de entrada para el cálculo
        dag=dag,
    )

    # =========================================================================
    # 6. DEFINICIÓN DE DEPENDENCIAS
    # =========================================================================

    # 1. start debe preceder a todas las tareas intermedias
    start >> odd_tasks
    start >> calculate_diff

    # 2. Dependencia compleja: cada tarea par depende de TODAS las tareas impares.
    # [T1, T3, T5, T7, T9] >> [T2, T4, T6, T8, T10]
    odd_tasks >> even_tasks

    # 3. Todas las tareas intermedias deben preceder a 'end'.
    all_intermediate_tasks = odd_tasks + even_tasks + [calculate_diff]
    all_intermediate_tasks >> end

    # NOTA: La dependencia start >> end está implícitamente satisfecha por el flujo completo.
