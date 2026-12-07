from _bootstrap import sandbox_key
from geotrack import GeoTrack

gt = GeoTrack('https://sandbox.track.nkuvu.com/api', auth=sandbox_key())

first = gt.call('GET /v1/assets')
second = list(gt.all('GET /v1/assets', page_size=2))
print(f"{'name':24} {'kind':10} {'motion':10} last seen")
for row in first:
    print(f"{row['name']:24} {row['kind']:10} {row.get('motion') or '-':10} {row.get('last_seen_at') or '-'}")
first_ids = {item['id'] for item in first}
second_ids = [item['id'] for item in second]
print(f"same items: {first_ids == set(second_ids)}; duplicates: {len(second_ids) - len(set(second_ids))}")
