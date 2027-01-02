import sys

import boto3
from botocore.config import Config

bucket, key = sys.argv[1:]
s3 = boto3.client(
    "s3",
    region_name="auto",
    endpoint_url="https://fly.storage.tigris.dev",
    config=Config(signature_version="s3v4"),
)
if s3.list_objects_v2(Bucket=bucket, Prefix=key).get("Contents"):
    sys.exit(f"{key} is published, and a published image never changes. Add a number to the version, such as -2.")
params = {"Bucket": bucket, "Key": key, "ACL": "public-read"}
print(f'url = "{s3.generate_presigned_url("put_object", Params=params, ExpiresIn=3600)}"')
print('header = "x-amz-acl: public-read"')
