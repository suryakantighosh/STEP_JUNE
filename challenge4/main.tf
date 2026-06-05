provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "good_bucket" {
  bucket = "challenge4-secure-bucket"
}

resource "aws_s3_bucket_acl" "good_acl" {
  bucket = aws_s3_bucket.good_bucket.id
  acl    = "private"
}

resource "aws_s3_bucket_versioning" "versioning" {
  bucket = aws_s3_bucket.good_bucket.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "encryption" {
  bucket = aws_s3_bucket.good_bucket.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "public_access" {
  bucket = aws_s3_bucket.good_bucket.id

  block_public_acls       = true
  ignore_public_acls      = true
  block_public_policy     = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_logging" "logging" {
  bucket        = aws_s3_bucket.good_bucket.id
  target_bucket = aws_s3_bucket.good_bucket.id
  target_prefix = "logs/"
}

resource "aws_security_group" "good_sg" {
  name = "good-sg"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]
  }
}

resource "aws_iam_policy" "good_policy" {
  name = "good-policy"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect = "Allow"
      Action = [
        "s3:GetObject"
      ]
      Resource = [
        "arn:aws:s3:::challenge4-secure-bucket/*"
      ]
    }]
  })
}