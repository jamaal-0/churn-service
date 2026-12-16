FROM python:3.11-slim

WORKDIR /app

COPY mlflow-requirements.txt .

RUN pip install --no-cache-dir -r mlflow-requirements.txt

COPY docker/mlflow/entrypoint.py .

EXPOSE 5000

ENTRYPOINT ["python", "entrypoint.py"]

CMD ["server"]

#CMD ["sh", "-c", "mlflow server --host 0.0.0.0 --port 5000 --backend-store-uri \"$MLFLOW_BACKEND_STORE_URI\" --artifacts-destination \"$MLFLOW_ARTIFACTS_DESTINATION\""]