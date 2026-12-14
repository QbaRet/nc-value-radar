terraform {
  backend "gcs" {
    bucket = "valueradar-517322-tfstate"
    prefix = "bootstrap"
  }
}
