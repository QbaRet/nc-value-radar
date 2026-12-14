variable "project_id" {
  type    = string
  default = "valueradar-517322"
}

variable "region" {
  type    = string
  default = "europe-central2"
}

variable "github_repo" {
  description = "owner/name of the only repository allowed to authenticate via WIF"
  type        = string
  default     = "QbaRet/nc-value-radar"
}
