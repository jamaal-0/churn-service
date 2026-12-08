variable "aws_region" {
    description = "AWS deployment region"
    type = string
    default = "eu-west-2"
}

variable "environment" {
    description = "Deployment environment"
    type = string
    default = "production"
}

variable "api_image_tag" {
    description = "The current tag for the Docker image"
    type = string
  
}

variable "mlflow_image_tag" {
    description = "The current tag for the Docker image"
    type = string
}

variable "github_repository" {
    description = "Working GitHub repository"
    type = string
}