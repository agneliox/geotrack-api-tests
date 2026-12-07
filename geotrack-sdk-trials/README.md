# GeoTrack Python SDK trial apps

These small scripts exercise the SDK against the sandbox only. Each app locates the SDK source and reads `GEOTRACK_KEY` (or `GEOTRACK_API_KEY`) from the workspace `.env`; it refuses keys without the `gtk_test_` prefix. From this folder, run an app directly:

```sh
python3 fleet.py
python3 alerts_reports.py
python3 place_idempotency.py
python3 errors.py
python3 webhook_local.py
python3 runtime_trips.py
```

From the repository root, prefix the app path with `geotrack-sdk-trials/`, for example `python3 geotrack-sdk-trials/fleet.py`. The runner also works by absolute path and defaults to the fleet app when no filename is given: `python3 /home/lhavanguane/NodeProjects/geotrack-api-tests/geotrack-sdk-trials/_run_with_workspace_env.py`. Pass an app filename to select another app.

`tracker_drive.py` was already run during this trial. It leaves its generated vehicle and history behind when the virtual tracker is deleted, so rerunning it adds another sandbox vehicle.

To rerun that scenario anyway: `python3 tracker_drive.py`.

`tracker_drive.py` deletes its virtual tracker in `finally`; `place_idempotency.py` deletes its place in `finally`. The sandbox API notes that deleting a virtual tracker keeps its generated vehicle and history.

## Trial report

1. **Apps:**
   - `fleet.py`: worked. The direct and paged calls returned the same 17 assets, with no duplicate IDs.
   - `tracker_drive.py`: tracker creation, engine start, drive, SOS, messages read, and tracker deletion worked. The state showed online with ignition on. At the immediate inspector read, the wire log contained tracker messages, but `ingest` and `alerts` were empty; this may need a delayed poll to tell whether it is timing or behavior.
   - `alerts_reports.py`: worked. It read two alerts; the trips CSV response was `str` with 2,048 characters.
   - `place_idempotency.py`: worked. Repeating the POST with the same key returned the same ID; exactly one matching place was visible, then deleted.
   - `errors.py`: worked. Missing trip: `404`, code `trip not found`, body `{'error': 'trip not found'}`. Monitoring: `403`, code `outside_key_scope`, body named `area: monitoring` and `need: read` (the test key's scope blocked it before a module-off result). Misspelt operation: `ValueError` before sending. Missing body: `TypeError` before sending. Bad test key: `401`, code `invalid_api_key`, body `{'error': 'invalid_api_key'}`.
   - `runtime_trips.py`: worked. Dynamic `request()`, typed `call()`, and paged `all()` results matched.
   - `webhook_local.py`: worked. A valid signature was accepted; wrong secret, changed body, and a timestamp 301 seconds old were refused.
   - Source SDK import reported version `0.1.0`, API version `1.0.0-dev`, and 440 operations.
2. **Bugs:** no confirmed SDK bugs. The missing-trip error uses the human-readable code `trip not found`, matching the brief's known inconsistency. The empty `ingest`/`alerts` at immediate tracker inspection is an observation to revisit with a delayed poll.
3. **Typing:** Python syntax compilation passed. Mypy was unavailable, and this Python installation has neither pip nor `ensurepip`, so strict type checking could not be run.
4. **README:** no incorrect guidance found in the exercised sections. List pagination, webhook signature handling, and CSV return types matched the observed behavior. Strict typing guidance was not verified because mypy could not be installed.
5. **Cleanup:** the created virtual tracker and place were deleted. As the sandbox documentation describes, deleting the tracker leaves its generated vehicle and history; the remaining vehicle is named `SDK trial tracker`. No webhook endpoint or job was created. No production requests were made.

The apps were rerun from this workspace after copying; fleet, alerts/report, place idempotency, error probes, runtime trips, and local webhook all worked. The direct `fleet.py` and `runtime_trips.py` commands now work from the repository root, as does `webhook_local.py`; Python compilation passed. `_bootstrap.py` finds the SDK source at the neighboring repository path, then loads a valid sandbox key from the workspace `.env` when an API app starts. Set `GEOTRACK_SDK_SOURCE` if the SDK source repository is elsewhere.
