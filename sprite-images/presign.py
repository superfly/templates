import datetime
import hashlib
import hmac
import sys
from urllib.parse import quote, urlencode

bucket, key = sys.argv[1:]
env = dict(line.rstrip("\n").split("=", 1) for line in sys.stdin if "=" in line)
host = f"{bucket}.fly.storage.tigris.dev"
now = datetime.datetime.now(datetime.timezone.utc)
day, stamp = now.strftime("%Y%m%d"), now.strftime("%Y%m%dT%H%M%SZ")
scope = f"{day}/auto/s3/aws4_request"
query = {
    "X-Amz-Algorithm": "AWS4-HMAC-SHA256",
    "X-Amz-Credential": f"{env['AWS_ACCESS_KEY_ID']}/{scope}",
    "X-Amz-Date": stamp,
    "X-Amz-Expires": "900",
    "X-Amz-SignedHeaders": "host",
}
if env.get("AWS_SESSION_TOKEN"):
    query["X-Amz-Security-Token"] = env["AWS_SESSION_TOKEN"]
params = urlencode(sorted(query.items()), quote_via=quote)
path = quote(f"/{key}")
request = f"PUT\n{path}\n{params}\nhost:{host}\n\nhost\nUNSIGNED-PAYLOAD"
to_sign = f"AWS4-HMAC-SHA256\n{stamp}\n{scope}\n{hashlib.sha256(request.encode()).hexdigest()}"
signer = f"AWS4{env['AWS_SECRET_ACCESS_KEY']}".encode()
for part in (day, "auto", "s3", "aws4_request", to_sign):
    signer = hmac.new(signer, part.encode(), hashlib.sha256).digest()
print(f'url = "https://{host}{path}?{params}&X-Amz-Signature={signer.hex()}"')
