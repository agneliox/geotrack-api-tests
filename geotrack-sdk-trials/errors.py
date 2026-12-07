from collections.abc import Callable
from typing import Any, cast
from _bootstrap import sandbox_key
from geotrack import GeoTrack, GeoTrackError

URL = 'https://sandbox.track.nkuvu.com/api'
gt = GeoTrack(URL, auth=sandbox_key())

def capture(label: str, action: Callable[[], object]) -> None:
    try:
        action()
    except GeoTrackError as error:
        print(label, 'status=', error.status, 'code=', error.code, 'body=', error.body)
    except (ValueError, TypeError) as error:
        print(label, type(error).__name__, str(error))
    else:
        print(label, 'unexpected success')

capture('missing trip', lambda: gt.call('GET /v1/trips/{id}', path={'id': '00000000-0000-4000-8000-000000000000'}))
capture('inactive module', lambda: gt.call('GET /v1/monitoring/cases'))
untyped = cast(Any, gt)
capture('misspelt operation', lambda: untyped.call('GET /v1/asssets'))
capture('missing body', lambda: untyped.call('POST /v1/pois'))
bad = GeoTrack(URL, auth='gtk_test_invalid_sdk_trial_key', attempts=1)
capture('bad key', lambda: bad.call('GET /v1/assets'))
