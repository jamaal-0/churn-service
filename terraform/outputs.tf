output "api_url" {
  description = "Public API endpoint"

  value = "http://${aws_lb.main.dns_name}"
}

output "alb_dns_name" {
  value = aws_lb.main.dns_name
}

output "ecr_api_repository" {
  value = data.aws_ecr_repository.api.repository_url
}

output "ecr_mlflow_repository" {
  value = data.aws_ecr_repository.mlflow.repository_url
}

output "s3_artifact_bucket" {
  value = aws_s3_bucket.artifacts.bucket
}

output "rds_endpoint" {
  value = aws_db_instance.mlflow.address
}

output "ecs_cluster" {
  value = aws_ecs_cluster.main.name
}