#aws account caller data
data "aws_caller_identity" "current" {
  
}

#define bucket
resource "aws_s3_bucket" "artifacts" {
    bucket = "churn-service-mlflow-artifacts-${data.aws_caller_identity.current.account_id}"

    tags = merge(local.common_tags, {Name = "aws_mlflow_s3_bucket"})
  
}

#define security rules

resource "aws_s3_bucket_server_side_encryption_configuration" "artifacts" {
    bucket = aws_s3_bucket.artifacts.id

    rule {
      apply_server_side_encryption_by_default {
        sse_algorithm = "AES256"
      }
    }
  
}

resource "aws_s3_bucket_public_access_block" "artifacts" {
    bucket = aws_s3_bucket.artifacts.id

    block_public_acls = true
    block_public_policy = true
    ignore_public_acls = true
    restrict_public_buckets = true
  
}

#define versioning
resource "aws_s3_bucket_versioning" "artifacts" {
    bucket = aws_s3_bucket.artifacts.id
    versioning_configuration {
      status = "Enabled"
    }
  
}