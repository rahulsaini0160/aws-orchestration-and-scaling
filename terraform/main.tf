terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  required_version = ">= 1.5.0"
}

provider "aws" {
  region = var.region
}

resource "aws_vpc" "mern_vpc" {
  cidr_block = var.vpc_cidr
  tags = { Name = "mern-vpc" }
}

