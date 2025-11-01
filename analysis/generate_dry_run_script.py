
import sys
sys.path.append('custom-images')
from custom_image_utils import shell_script_generator

args = {
    'image_name': 'custom-image-1-5-9',
    'dataproc_version': '1.5.9-debian10',
    'dataproc_base_image': 'projects/my-test-project/global/images/dataproc-1-5-9-debian10',
    'customization_script': 'custom-images/examples/customization_script.sh',
    'zone': 'us-central1-f',
    'gcs_bucket': 'gs://my-test-bucket',
    'project_id': 'my-test-project',
    'network': '',
    'subnetwork': '',
    'no_external_ip': False,
    'service_account': '',
    'extra_sources': {},
    'disk_size': 30,
    'machine_type': 'n1-standard-1',
    'accelerator': '',
    'storage_location': '',
    'shutdown_timer_in_sec': 300,
    'dry_run': True,
    'trusted_cert': '',
    'metadata': '',
    'family': '',
    'optional_components': ''
}

generator = shell_script_generator.Generator()
script = generator.generate(args)
print(script)
