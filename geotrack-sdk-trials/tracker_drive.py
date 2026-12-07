import time
from _bootstrap import sandbox_key
from geotrack import GeoTrack

gt = GeoTrack('https://sandbox.track.nkuvu.com/api', auth=sandbox_key())
catalog = gt.call('GET /v1/sandbox')
print('Sandbox catalog received.')
models = catalog.get('models', [])
places = catalog.get('places', [])
if not models or not places:
    raise RuntimeError('Sandbox did not list any tracker models or places')
model = models[0]
place = places[0]
tracker_id = ''
try:
    created = gt.call('POST /v1/sandbox/trackers', body={'modelId': model['id'], 'name': 'SDK trial tracker'})
    tracker_id = created['id']
    path = {'id': tracker_id}
    gt.call('POST /v1/sandbox/trackers/{id}/actions', path=path, body={'action': 'start engine'})
    gt.call('POST /v1/sandbox/trackers/{id}/actions', path=path, body={'action': 'drive', 'to': place})
    state = None
    for _ in range(10):
        trackers = gt.call('GET /v1/sandbox/trackers')
        current = next((item for item in trackers if item['id'] == tracker_id), None)
        if current is not None and current['state'] is not None:
            state = current['state']
            break
        time.sleep(1)
    print('tracker state:', state)
    gt.call('POST /v1/sandbox/trackers/{id}/actions', path=path, body={'action': 'sos'})
    print('messages:', gt.call('GET /v1/sandbox/trackers/{id}/messages', path=path))
finally:
    if tracker_id:
        gt.call('DELETE /v1/sandbox/trackers/{id}', path={'id': tracker_id})
        print('created tracker removed')
