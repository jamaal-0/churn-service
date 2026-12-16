import mlflow.pyfunc

model_uri = "models:/churn-model_test/1"

model = mlflow.pyfunc.load_model(model_uri)

print("Successfully loaded registered model!")