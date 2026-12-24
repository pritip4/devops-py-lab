# Week 4: start with an image registry. Set a billing alert first, and run
# `terraform destroy` when you finish a session.
terraform {
  required_version = ">= 1.5"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  # Week 3, Saturday: create an S3 bucket and a lock table, then enable this.
  # backend "s3" {
  #   bucket         = "YOUR-STATE-BUCKET"
  #   key            = "pyapp/terraform.tfstate"
  #   region         = "ap-south-1"
  #   dynamodb_table = "terraform-locks"
  # }
}

variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "repo_name" {
  type    = string
  default = "pyapp"
}

provider "aws" {
  region = var.region
}

resource "aws_ecr_repository" "app" {
  name                 = var.repo_name
  image_tag_mutability = "IMMUTABLE"
  force_delete         = true

  image_scanning_configuration {
    scan_on_push = true
  }
}

output "repository_url" {
  value = aws_ecr_repository.app.repository_url
}

# Next steps in the guide: a VPC module, an ECS Fargate service or an EKS cluster,
# an IAM role for GitHub Actions (OIDC), and a CloudWatch alarm.
