#api repo
resource "aws_ecr_repository" "api" {
  name = "churn-service-api"

  image_scanning_configuration {
    scan_on_push = true
  }

  image_tag_mutability = "IMMUTABLE"

  tags = local.common_tags
}

#mlflow repo
resource "aws_ecr_repository" "mlflow" {
  name = "churn-service-mlflow"

  image_scanning_configuration {
    scan_on_push = true
  }

  image_tag_mutability = "IMMUTABLE"

  tags = local.common_tags
}