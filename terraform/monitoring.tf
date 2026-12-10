resource "aws_cloudwatch_log_group" "api" {
  name              = "/ecs/churn-api"
  retention_in_days = 30

  tags = local.common_tags
}

resource "aws_cloudwatch_log_group" "mlflow" {
  name              = "/ecs/churn-mlflow"
  retention_in_days = 30

  tags = local.common_tags
}