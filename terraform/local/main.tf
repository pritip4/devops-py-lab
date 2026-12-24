# Week 3: uses your local Docker, so there is no cloud bill.
# On Windows (PowerShell) you may need: provider "docker" { host = "npipe:////.//pipe//docker_engine" }
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

variable "external_port" {
  type    = number
  default = 8082
}

variable "app_version" {
  type    = string
  default = "1.0.0"
}

resource "docker_image" "app" {
  name = "pyapp:tf"
  build {
    context = "${path.module}/../../app"
  }
}

resource "docker_container" "app" {
  name  = "pyapp-tf"
  image = docker_image.app.image_id
  env   = ["APP_VERSION=${var.app_version}"]
  ports {
    internal = 8080
    external = var.external_port
  }
}

output "url" {
  value = "http://localhost:${var.external_port}"
}
