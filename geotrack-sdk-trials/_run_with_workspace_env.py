"""Run one trial app; default to the fleet list when no filename is given."""
import runpy
import sys
from pathlib import Path

trial_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(trial_dir))
app_name = sys.argv[1] if len(sys.argv) > 1 else 'fleet.py'
app_path = (trial_dir / app_name).resolve()
if app_path.parent != trial_dir or not app_path.is_file() or app_path.suffix != '.py':
    raise SystemExit('Usage: python3 _run_with_workspace_env.py [fleet.py|tracker_drive.py|alerts_reports.py|place_idempotency.py|errors.py|runtime_trips.py|webhook_local.py]')
runpy.run_path(str(app_path), run_name='__main__')
