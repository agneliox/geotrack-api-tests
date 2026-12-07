"""Find the repository SDK source and load its sandbox key for standalone trials."""
from __future__ import annotations

import os
import sys
from pathlib import Path

TRIAL_DIR = Path(__file__).resolve().parent
WORKSPACE = TRIAL_DIR.parent
SDK_SOURCE = Path(os.environ.get(
    'GEOTRACK_SDK_SOURCE',
    '/home/lhavanguane/NodeProjects/geotrack-saas/packages/sdk-python/src',
))
if SDK_SOURCE.is_dir() and str(SDK_SOURCE) not in sys.path:
    sys.path.insert(0, str(SDK_SOURCE))


def sandbox_key() -> str:
    key = os.environ.get('GEOTRACK_KEY')
    if key and key.startswith('gtk_test_'):
        return key

    env_file = WORKSPACE / '.env'
    if env_file.is_file():
        values: dict[str, str] = {}
        for raw_line in env_file.read_text().splitlines():
            line = raw_line.strip().removeprefix('export ')
            name, separator, value = line.partition('=')
            if separator and name.strip() in {'GEOTRACK_KEY', 'GEOTRACK_API_KEY'}:
                values[name.strip()] = value.strip().strip('"').strip("'")
        for name in ('GEOTRACK_KEY', 'GEOTRACK_API_KEY'):
            candidate = values.get(name, '')
            if candidate.startswith('gtk_test_'):
                return candidate

    if not key:
        raise SystemExit('Set GEOTRACK_KEY or GEOTRACK_API_KEY in the workspace .env')
    raise SystemExit('GeoTrack trial apps require a sandbox key beginning gtk_test_')
