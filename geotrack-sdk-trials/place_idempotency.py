import uuid
from _bootstrap import sandbox_key
from geotrack import GeoTrack

gt = GeoTrack('https://sandbox.track.nkuvu.com/api', auth=sandbox_key())
key = f'sdk-trial-{uuid.uuid4()}'
body = {'name': 'SDK trial place', 'lat': -25.97, 'lon': 32.58, 'radiusM': 150}
place = gt.call('POST /v1/pois', body=body, idempotency_key=key)
again = gt.call('POST /v1/pois', body=body, idempotency_key=key)
print('same result:', place['id'] == again['id'])
try:
    print('visible match count:', sum(item['id'] == place['id'] for item in gt.call('GET /v1/pois')))
finally:
    gt.call('DELETE /v1/pois/{id}', path={'id': place['id']})
    print('created place removed')
