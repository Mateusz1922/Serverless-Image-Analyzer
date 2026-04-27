# 1. Konfiguracja dostawcy (Provider)
provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"

  skip_credentials_validation = true
  skip_metadata_api_check     = true
  s3_use_path_style           = true
  skip_requesting_account_id  = true  # Przyspiesza działanie, nie pyta o ID konta

  # Gadaj z LocalStackem
  endpoints {
    s3       = "http://localhost:4566"
    dynamodb = "http://localhost:4566"
  }
}

# 2. Definicja Bucket S3
resource "aws_s3_bucket" "image_bucket" {
  bucket = "terraform-managed-images"
}

# 3. Definicja Tabeli DynamoDB
resource "aws_dynamodb_table" "metadata_table" {
  name           = "TerraformImageMetadata"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "ImageID"

  attribute {
    name = "ImageID"
    type = "S"
  }

  timeouts {
    create = "1m"
    update = "1m"
  }
}