variable "region" {
  description = "OCI region, e.g. uk-london-1"
  default     = "uk-london-1"
}

variable "tenancy_ocid" {
  description = "Tenancy OCID (used to list availability domains)"
}

variable "compartment_ocid" {
  description = "Compartment to deploy into"
}

variable "image_url" {
  description = "Image in OCI Registry, e.g. lhr.ocir.io/<namespace>/council-reports:latest"
}

variable "allowed_cidr" {
  description = "Who can reach the demo on port 8000. Narrow this for a real pilot."
  default     = "0.0.0.0/0"
}
