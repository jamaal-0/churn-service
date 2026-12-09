#define rds subnet
resource "aws_db_subnet_group" "main" {
    subnet_ids = aws_subnet.private[*].id

  tags = local.common_tags
}

#define rds configuration
resource "aws_db_instance" "mlflow" {
    identifier = "churn-mlflow-db"

    engine = "postgres"
    engine_version = "16"
    instance_class = "db.t3.micro"

        allocated_storage     = 20

    max_allocated_storage = 50
    storage_type          = "gp3"
    storage_encrypted     = true

    db_name  = var.db_name
    username = var.db_username
    manage_master_user_password = true

    db_subnet_group_name   = aws_db_subnet_group.main.name
    vpc_security_group_ids = [aws_security_group.rds.id]

    publicly_accessible = false
    backup_retention_period = 7
    multi_az = false
    skip_final_snapshot = true
    deletion_protection = false

    tags = merge(local.common_tags, {Name = "mlflow_db"})
}