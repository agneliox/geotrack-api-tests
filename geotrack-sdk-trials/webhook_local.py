import hashlib
import hmac
import json
import time
from _bootstrap import TRIAL_DIR
from geotrack import read_webhook

secret = 'local-sdk-trial-secret'
body = json.dumps({'id': 'evt_local_test', 'type': 'alert.sos'}).encode()
now = int(time.time())

def signature(key: str, timestamp: int, raw: bytes) -> str:
    digest = hmac.new(key.encode(), f'{timestamp}.'.encode() + raw, hashlib.sha256).hexdigest()
    return f't={timestamp},v1={digest}'

assert read_webhook(secret, body, signature(secret, now, body)) is not None
assert read_webhook('wrong-secret', body, signature(secret, now, body)) is None
assert read_webhook(secret, body + b' ', signature(secret, now, body)) is None
assert read_webhook(secret, body, signature(secret, now - 301, body)) is None
print('valid accepted; wrong secret, changed body, and stale timestamp refused')
