# 読むためのTerraformの設定ファイル（このファイルは実行しません）
# 何を作ろうとしているか、読み取ってみよう

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "ap-northeast-1"
}

variable "app_name" {
  description = "アプリの名前（作るものの名前に使う）"
  type        = string
  default     = "photo-app"
}

# 写真を保存する入れ物（S3バケット）
resource "aws_s3_bucket" "photos" {
  bucket = "${var.app_name}-photos-example"

  tags = {
    Environment = "dev"
  }
}

# バケットを、インターネットに公開しない設定
resource "aws_s3_bucket_public_access_block" "photos" {
  bucket = aws_s3_bucket.photos.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# APIサーバーを動かす仮想サーバー（EC2）
resource "aws_instance" "api" {
  ami           = "ami-0123456789abcdef0" # 例として書いた値（実在しない）
  instance_type = "t3.micro"

  tags = {
    Name        = "${var.app_name}-api"
    Environment = "dev"
  }
}

output "bucket_name" {
  value = aws_s3_bucket.photos.bucket
}
