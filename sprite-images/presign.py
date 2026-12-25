import sys

import boto3
from botocore.config import Config

bucket, key = sys.argv[1:]
s3 = boto3.client("s3", config=Config(signature_version="s3v4"))
url = s3.generate_presigned_url("put_object", Params={"Bucket": bucket, "Key": key}, ExpiresIn=900)
print(f'url = "{url}"')
