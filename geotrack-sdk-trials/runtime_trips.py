from datetime import datetime, timedelta, timezone
from _bootstrap import sandbox_key
from geotrack import GeoTrack

gt = GeoTrack('https://sandbox.track.nkuvu.com/api', auth=sandbox_key())
assets = gt.call('GET /v1/assets')
if not assets:
    print('No assets available for runtime trip path comparison.')
else:
    asset_id = assets[0]['id']
    end = datetime.now(timezone.utc)
    query = {'from': (end - timedelta(days=7)).isoformat(), 'to': end.isoformat()}
    dynamic = gt.request('GET', f'/v1/assets/{asset_id}/trips', query=query)
    typed_query = {'from': query['from'], 'to': query['to']}
    typed = gt.call('GET /v1/assets/{id}/trips', path={'id': asset_id}, query=typed_query)
    paged = list(gt.all('GET /v1/assets/{id}/trips', path={'id': asset_id}, query=typed_query, page_size=2))
    print('runtime and typed equal:', dynamic == typed, 'typed and all equal:', typed == paged)
