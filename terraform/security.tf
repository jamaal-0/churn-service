# ALB security group
resource "aws_security_group" "alb" {
  name   = "churn-alb-sg"
  vpc_id = aws_vpc.main.id
}

# API security group
resource "aws_security_group" "api" {
  name   = "churn-api-sg"
  vpc_id = aws_vpc.main.id
}

# MLflow security group
resource "aws_security_group" "mlflow" {
  name   = "churn-mlflow-sg"
  vpc_id = aws_vpc.main.id
}

# RDS security group
resource "aws_security_group" "rds" {
  name   = "churn-rds-sg"
  vpc_id = aws_vpc.main.id
}


#alb security group rules

# Allow HTTP traffic from the internet
resource "aws_vpc_security_group_ingress_rule" "alb_http" {
  security_group_id = aws_security_group.alb.id

  from_port   = 80
  to_port     = 80
  ip_protocol = "tcp"
  cidr_ipv4   = "0.0.0.0/0"
}

#allow traffic http traffic from the internet to port 5000 that will be forwarded to mlflow using the listener 
resource "aws_vpc_security_group_ingress_rule" "alb_mlflow" {
  security_group_id = aws_security_group.alb.id

  from_port   = 5000
  to_port     = 5000
  ip_protocol = "tcp"
  cidr_ipv4   = "0.0.0.0/0"
}

# Allow traffic from ALB to API
resource "aws_vpc_security_group_egress_rule" "alb_to_api" {
  security_group_id            = aws_security_group.alb.id
  referenced_security_group_id = aws_security_group.api.id

  from_port   = 8000
  to_port     = 8000
  ip_protocol = "tcp"
}

# Allow traffic from ALB to MLFLOW
resource "aws_vpc_security_group_egress_rule" "alb_to_mlflow" {
  security_group_id            = aws_security_group.alb.id
  referenced_security_group_id = aws_security_group.mlflow.id

  from_port   = 5000
  to_port     = 5000
  ip_protocol = "tcp"
}



#api security group rules
#allow traffic from alb
resource "aws_vpc_security_group_ingress_rule" "api_from_alb" {
  security_group_id            = aws_security_group.api.id
  referenced_security_group_id = aws_security_group.alb.id

  from_port   = 8000
  to_port     = 8000
  ip_protocol = "tcp"

}

#allow traffic to mlflow
resource "aws_vpc_security_group_egress_rule" "api_to_mlflow" {
  security_group_id            = aws_security_group.api.id
  referenced_security_group_id = aws_security_group.mlflow.id

  from_port   = 5000
  to_port     = 5000
  ip_protocol = "tcp"

}

#allow traffic from api to internet
resource "aws_vpc_security_group_egress_rule" "api_https" {
  security_group_id = aws_security_group.api.id
  from_port         = 443
  to_port           = 443
  ip_protocol       = "tcp"
  cidr_ipv4         = "0.0.0.0/0"

}

#mlflow security group rules
#allow traffic from api
resource "aws_vpc_security_group_ingress_rule" "mlflow_from_api" {
  security_group_id            = aws_security_group.mlflow.id
  referenced_security_group_id = aws_security_group.api.id
  from_port                    = 5000
  to_port                      = 5000
  ip_protocol                  = "tcp"

}

#allow traffic from alb
resource "aws_vpc_security_group_ingress_rule" "mlflow_from_alb" {
  security_group_id            = aws_security_group.mlflow.id
  referenced_security_group_id = aws_security_group.alb.id
  from_port                    = 5000
  to_port                      = 5000
  ip_protocol                  = "tcp"

}

#allow traffic to rds
resource "aws_vpc_security_group_egress_rule" "mlflow_to_rds" {
  security_group_id            = aws_security_group.mlflow.id
  referenced_security_group_id = aws_security_group.rds.id
  from_port                    = 5432
  to_port                      = 5432
  ip_protocol                  = "tcp"

}

#allow traffic to internet
resource "aws_vpc_security_group_egress_rule" "mlflow_https" {
  security_group_id = aws_security_group.mlflow.id
  from_port         = 443
  to_port           = 443
  ip_protocol       = "tcp"
  cidr_ipv4         = "0.0.0.0/0"

}

#rds security group rules
#allow traffic from mlflow
resource "aws_vpc_security_group_ingress_rule" "rds_from_mlflow" {
  security_group_id            = aws_security_group.rds.id
  referenced_security_group_id = aws_security_group.mlflow.id
  from_port                    = 5432
  to_port                      = 5432
  ip_protocol                  = "tcp"

}