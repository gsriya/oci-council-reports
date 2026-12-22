# Deploys the reports app on Oracle Cloud Infrastructure:
# VCN + public subnet -> OCI Container Instance running the image from OCI Registry,
# plus an Object Storage bucket for raw report exports.
# Written for this proof of concept; not yet applied to a live tenancy.

terraform {
  required_providers {
    oci = { source = "oracle/oci" }
  }
}

provider "oci" {
  region = var.region
}

data "oci_identity_availability_domains" "ads" {
  compartment_id = var.tenancy_ocid
}

data "oci_objectstorage_namespace" "ns" {
  compartment_id = var.compartment_ocid
}

resource "oci_core_vcn" "vcn" {
  compartment_id = var.compartment_ocid
  cidr_blocks    = ["10.0.0.0/16"]
  display_name   = "council-reports-vcn"
}

resource "oci_core_internet_gateway" "igw" {
  compartment_id = var.compartment_ocid
  vcn_id         = oci_core_vcn.vcn.id
  display_name   = "council-reports-igw"
}

resource "oci_core_route_table" "rt" {
  compartment_id = var.compartment_ocid
  vcn_id         = oci_core_vcn.vcn.id
  route_rules {
    destination       = "0.0.0.0/0"
    network_entity_id = oci_core_internet_gateway.igw.id
  }
}

resource "oci_core_security_list" "web" {
  compartment_id = var.compartment_ocid
  vcn_id         = oci_core_vcn.vcn.id
  display_name   = "council-reports-web"

  egress_security_rules {
    destination = "0.0.0.0/0"
    protocol    = "all"
  }

  ingress_security_rules {
    source   = var.allowed_cidr
    protocol = "6" # TCP
    tcp_options {
      min = 8000
      max = 8000
    }
  }
}

resource "oci_core_subnet" "public" {
  compartment_id    = var.compartment_ocid
  vcn_id            = oci_core_vcn.vcn.id
  cidr_block        = "10.0.1.0/24"
  display_name      = "council-reports-public"
  route_table_id    = oci_core_route_table.rt.id
  security_list_ids = [oci_core_security_list.web.id]
}

resource "oci_objectstorage_bucket" "exports" {
  compartment_id = var.compartment_ocid
  namespace      = data.oci_objectstorage_namespace.ns.namespace
  name           = "council-reports-exports"
  access_type    = "NoPublicAccess"
}

resource "oci_container_instances_container_instance" "app" {
  compartment_id      = var.compartment_ocid
  availability_domain = data.oci_identity_availability_domains.ads.availability_domains[0].name
  display_name        = "council-reports"
  shape               = "CI.Standard.E4.Flex"

  shape_config {
    ocpus         = 1
    memory_in_gbs = 4
  }

  containers {
    display_name = "api"
    image_url    = var.image_url
  }

  vnics {
    subnet_id             = oci_core_subnet.public.id
    is_public_ip_assigned = true
  }
}
