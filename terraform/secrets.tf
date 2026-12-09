data "aws_secretsmanager_secret" "rds_credentials" {
  arn = aws_db_instance.mlflow.master_user_secret[0].secret_arn
}