output "container_instance_id" {
  value = oci_container_instances_container_instance.app.id
}

output "exports_bucket" {
  value = oci_objectstorage_bucket.exports.name
}
