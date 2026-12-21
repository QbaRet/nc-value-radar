resource "google_artifact_registry_repository" "containers" {
  repository_id = "containers"
  format        = "DOCKER"
  location      = var.region

  cleanup_policy_dry_run = false
  cleanup_policies {
    id     = "keep-recent"
    action = "KEEP"
    most_recent_versions {
      keep_count = 10
    }
  }
  cleanup_policies {
    id     = "delete-old"
    action = "DELETE"
    condition {
      older_than = "2592000s"
    }
  }
}

resource "google_bigquery_dataset" "raw" {
  dataset_id = "raw"
  location   = var.region
}
