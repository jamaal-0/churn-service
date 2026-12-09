resource "aws_service_discovery_private_dns_namespace" "main" {
    name = "churn.internal"
    vpc = aws_vpc.main.id
  
}

resource "aws_service_discovery_service" "mlflow" {
    name = "mlflow"

    dns_config {
    namespace_id = aws_service_discovery_private_dns_namespace.main.id

    dns_records {
      ttl  = 10
      type = "A"
    }

    routing_policy = "MULTIVALUE"
  }

#   health_check_custom_config {
#     failure_threshold = 1
#   }
  
}

#what is the purpose of the failure threshold and can it be removed?
#explain the s3 and rds and cloudmap files code as well as their purpose.