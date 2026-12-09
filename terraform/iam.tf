#task execution role 
resource "aws_iam_role" "execution_role" {
    name = "churn_ecs_execution_role"

    assume_role_policy = jsondecode({
        version = "2012-10-17"

        Statement = [{
            Effect = "Allow"

            Principal = {
                Service = "ecs-tasks.amazonaws.com"
            }

            Action = "sts:AssumeRole"
        }]
    })
  
}

#task execution role attach policy 

resource "aws_iam_role_policy_attachment" "execution_policy" {
    role = aws_iam_role.execution_role.name

    policy_arn = "arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy"
  
}

#attach rds pocily to execution role

resource "aws_iam_role_policy" "execution_secrets" {
    name = "churn-secrets-access"
    role = aws_iam_role.ecs_execution.id

    policy = jsonencode({
        Version = "2012-10-17"

        Statement = [{
        Effect = "Allow"

        Action = [
            "secretsmanager:GetSecretValue"
        ]

        Resource = [
            aws_db_instance.mlflow.master_user_secret[0].secret_arn
        ]
        }]
    })
  
}

#mlflow task role 
resource "aws_iam_role" "mlflow_task" {
  name = "churn-mlflow-task-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"

    Statement = [{
      Effect = "Allow"

      Principal = {
        Service = "ecs-tasks.amazonaws.com"
      }

      Action = "sts:AssumeRole"
    }]
  })
}

#attach s3 policy to mlflow task role
resource "aws_iam_role_policy" "mlflow_s3" {
  name = "mlflow-s3-access"
  role = aws_iam_role.mlflow_task.id

  policy = jsonencode({
    Version = "2012-10-17"

    Statement = [{
      Effect = "Allow"

      Action = [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject"
      ]

      Resource = "${aws_s3_bucket.artifacts.arn}/*"
    }, {
      Effect = "Allow"

      Action = [
        "s3:ListBucket"
      ]

      Resource = aws_s3_bucket.artifacts.arn
    }]
  })
}
