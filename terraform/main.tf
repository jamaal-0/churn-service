terraform {
    required_version = ">= 1.5.0"

    required_providers {
        aws = {
            source = "hashicorp/aws"
            version = "~> 6.0"
        }
    }
}

provider "aws" {
    region = var.aws_region
}

locals {
    project = "churn-service"

    common_tags = {
        Project = locals.project
        Environment = var.environment
        ManagedBy = "Terraform"
    }
}