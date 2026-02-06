# Backend is in a separate project
terraform {
  backend "gcs" {
    bucket = "tf-backends-krozario-gcloud"
    prefix = "terraform/state/email-bot"
  }
}

provider "google" {
  region  = "asia-southeast1"
  project = "agentspace-krozario" # project ID not the name
}


data "google_client_config" "this" {
  provider = google
}
