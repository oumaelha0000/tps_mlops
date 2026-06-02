from dagster import job, op
import os

@op
def ingest():
    os.system("python pipeline/ingest.py")

@op
def validate(ingest_done):
    os.system("python pipeline/validate.py")

@op
def transform(validate_done):
    os.system("cd dbt_pipeline && dbt run --profiles-dir .")

@op
def test_data(transform_done):
    os.system("cd dbt_pipeline && dbt test --profiles-dir .")

@job
def ventes_pipeline():
    test_data(transform(validate(ingest())))
