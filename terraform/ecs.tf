

#ecs cluster
resource "aws_ecs_cluster" "main" {
  name = "churn-cluster"

  setting {
    name  = "containerInsights"
    value = "enabled"
  }

  tags = local.common_tags
}

#api task definition
resource "aws_ecs_task_definition" "api" {
  family                   = "churn-api"
  requires_compatibilities = ["FARGATE"]

  network_mode = "awsvpc"

  cpu    = 512
  memory = 2048

  execution_role_arn = aws_iam_role.ecs_execution.arn
  task_role_arn = aws_iam_role.api_task.arn


  container_definitions = jsonencode([{
    name  = "api"
    image = "${data.aws_ecr_repository.api.repository_url}:${var.api_image_tag}"

    essential = true

    portMappings = [{
      containerPort = 8000
      protocol      = "tcp"
    }]

    environment = [
      {
        name  = "MLFLOW_TRACKING_URI"
        value = "http://mlflow.churn.internal:5000"
      },
      {
        name  = "MLFLOW_MODEL_NAME"
        value = "churn-model_test"
      },
      {
        name  = "MLFLOW_MODEL_VERSION"
        value = "1"
      }
    ]

    logConfiguration = {
      logDriver = "awslogs"

      options = {
        "awslogs-group"         = aws_cloudwatch_log_group.api.name
        "awslogs-region"        = var.aws_region
        "awslogs-stream-prefix" = "api"
      }
    }
  }])

  tags = local.common_tags
}

#mlflow task definition
resource "aws_ecs_task_definition" "mlflow" {
  family                   = "churn-mlflow"
  requires_compatibilities = ["FARGATE"]

  network_mode = "awsvpc"

  cpu    = 512
  memory = 2048

  execution_role_arn = aws_iam_role.ecs_execution.arn
  task_role_arn      = aws_iam_role.mlflow_task.arn

  container_definitions = jsonencode([{
    name  = "mlflow"
    image = "${data.aws_ecr_repository.mlflow.repository_url}:${var.mlflow_image_tag}"

    essential = true

    portMappings = [{
      containerPort = 5000
      protocol      = "tcp"
    }]

    environment = [
      {
        name  = "DB_HOST"
        value = aws_db_instance.mlflow.address
      },
      {
        name  = "DB_NAME"
        value = var.db_name
      },
      {
        name  = "DB_USER"
        value = var.db_username
      },
      {
        name  = "MLFLOW_ARTIFACTS_DESTINATION"
        value = "s3://${aws_s3_bucket.artifacts.bucket}"
      },
      {
        name  = "MLFLOW_ALLOWED_HOSTS"
        value = "mlflow.churn.internal:5000,${aws_lb.main.dns_name}:5000,10.0.11.*,10.0.12.*,127.0.0.1"
      }
    ]

    secrets = [
      {
        name      = "DB_PASSWORD"
        valueFrom = "${aws_db_instance.mlflow.master_user_secret[0].secret_arn}:password::"
      }
    ]

    logConfiguration = {
      logDriver = "awslogs"

      options = {
        "awslogs-group"         = aws_cloudwatch_log_group.mlflow.name
        "awslogs-region"        = var.aws_region
        "awslogs-stream-prefix" = "mlflow"
      }
    }
  }])

  tags = local.common_tags
}

#mlflow service
resource "aws_ecs_service" "mlflow" {
  name            = "churn-mlflow-service"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.mlflow.arn

  desired_count                     = 1
  launch_type                       = "FARGATE"
  health_check_grace_period_seconds = 120
  enable_execute_command = true

  network_configuration {
    subnets          = aws_subnet.private[*].id
    security_groups  = [aws_security_group.mlflow.id]
    assign_public_ip = false
  }

  load_balancer {
    target_group_arn = aws_lb_target_group.mlflow.arn
    container_name   = "mlflow"
    container_port   = 5000
  }

  service_registries {
    registry_arn = aws_service_discovery_service.mlflow.arn
  }

  depends_on = [
    aws_db_instance.mlflow,
    aws_lb_listener.mlflow_http
  ]
}

#api service
resource "aws_ecs_service" "api" {
  name            = "churn-api-service"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.api.arn
  enable_execute_command = true

  desired_count                     = 1
  launch_type                       = "FARGATE"
  health_check_grace_period_seconds = 120

  network_configuration {
    subnets          = aws_subnet.private[*].id
    security_groups  = [aws_security_group.api.id]
    assign_public_ip = false
  }

  load_balancer {
    target_group_arn = aws_lb_target_group.api.arn
    container_name   = "api"
    container_port   = 8000
  }

  depends_on = [
    aws_lb_listener.api_http,
    aws_ecs_service.mlflow
  ]
}