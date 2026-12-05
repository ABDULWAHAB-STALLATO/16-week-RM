"""Headless Streamlit AppTest coverage; this is not browser screenshot testing."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def check():
    from streamlit.testing.v1 import AppTest
    results = []
    for name in ["D71/app_day71.py", "D72/app_day72.py", "D76/capstone/app.py"]:
        app = AppTest.from_file(str(ROOT/name), default_timeout=60).run()
        assert not app.exception, [x.message for x in app.exception]
        results.append({"app": name, "view": "initial", "status": "passed"})
        if name.startswith("D71"):
            app.button[0].click().run()
            assert not app.exception and len(app.metric) >= 3
            results.append({"app": name, "view": "prediction form submitted", "status": "passed"})
        if name.startswith("D76"):
            for module in ["PSX Analytics", "Machine Learning Lab", "Earth Observation"]:
                app.sidebar.radio[0].set_value(module).run()
                assert not app.exception, [x.message for x in app.exception]
                results.append({"app": name, "view": module, "status": "passed"})
    return results


if __name__ == "__main__":
    result = check()
    (ROOT/"roadmap_reports/app_checks.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
