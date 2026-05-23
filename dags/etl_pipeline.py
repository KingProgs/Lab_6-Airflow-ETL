from airflow.decorators import dag, task
from datetime import datetime
import pandas as pd


@dag(
    dag_id="etl_pipeline",
    schedule="@hourly",
    start_date=datetime(2026, 5, 1),
    catchup=False,
    tags=["etl", "lab6"]
)
def simple_etl_pipeline():

    # ---------------- EXTRACT ----------------
    @task
    def extract():

        json_data = {
            "user": {
                "id": 1,
                "name": "Ivan",
                "contacts": {
                    "email": "ivan@gmail.com",
                    "phone": "+380991112233"
                }
            }
        }

        print("\n=== EXTRACT STEP ===")
        print(json_data)

        return json_data

    # ---------------- TRANSFORM ----------------
    @task
    def transform(data: dict):

        transformed_data = {
            "id": data["user"]["id"],
            "name": data["user"]["name"],
            "email": data["user"]["contacts"]["email"],
            "phone": data["user"]["contacts"]["phone"]
        }

        print("\n=== TRANSFORM STEP ===")
        print(transformed_data)

        return transformed_data

    # ---------------- LOAD ----------------
    @task
    def load(data: dict):

        df = pd.DataFrame([data])

        print("\n=== LOAD STEP ===")
        print(df.to_string(index=False))

        return "ETL completed successfully"

    # Pipeline
    extracted_data = extract()
    transformed_data = transform(extracted_data)
    load(transformed_data)


# DAG object
etl_dag = simple_etl_pipeline()