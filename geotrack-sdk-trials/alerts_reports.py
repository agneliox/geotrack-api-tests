from datetime import datetime, timedelta, timezone
from _bootstrap import sandbox_key
from geotrack import GeoTrack

gt = GeoTrack('https://sandbox.track.nkuvu.com/api', auth=sandbox_key())
alerts = gt.call('GET /v1/alerts', query={'limit': 2})
print('alerts:', len(alerts.get('alerts', [])))
end = datetime.now(timezone.utc)
start = end - timedelta(days=7)
csv = gt.call('GET /v1/reports/{kind}', path={'kind': 'trips'}, query={
    'format': 'csv', 'from': start.isoformat(), 'to': end.isoformat(),
})
print('trips report:', type(csv).__name__, 'characters:', len(csv))
