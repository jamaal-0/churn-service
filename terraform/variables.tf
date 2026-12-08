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