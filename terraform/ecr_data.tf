data "aws_ecr_repository" "api" {
  name = "churn-service-api"
}

data "aws_ecr_repository" "mlflow" {
  name = "churn-service-mlflow"
}