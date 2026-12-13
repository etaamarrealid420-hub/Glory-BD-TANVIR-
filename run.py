import os
import runpy

pw = "tanvirrxmals7"
for k in ("ADMIN_PASSWORD", "ADMIN_PASS", "PANEL_PASSWORD", "ADMIN_SECRET"):
    os.environ[k] = pw

runpy.run_path("app.py", run_name="__main__")
