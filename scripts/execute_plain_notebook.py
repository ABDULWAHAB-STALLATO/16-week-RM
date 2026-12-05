"""Execute plain-Python notebook cells without Jupyter, preserving real outputs.

This fallback is intentionally limited: no magics, widgets or IPython shell
syntax. It executes actual source sequentially, captures stdout/stderr and PNG
figures, and records the execution method. It does not claim Jupyter verification.
"""
import base64
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import traceback

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.pyplot as plt


def execute(path):
    path = Path(path).resolve()
    notebook = json.loads(path.read_text(encoding="utf-8"))
    namespace = {"__name__": "__main__"}
    os.chdir(path.parent)
    active_outputs = []

    def show(*args, **kwargs):
        for number in plt.get_fignums():
            figure = plt.figure(number)
            buffer = io.BytesIO()
            figure.savefig(buffer, format="png", bbox_inches="tight", dpi=95)
            active_outputs.append({"output_type": "display_data", "metadata": {},
                "data": {"image/png": base64.b64encode(buffer.getvalue()).decode("ascii"),
                         "text/plain": "Actual Matplotlib figure from sequential Python execution"}})
        plt.close("all")

    plt.show = show
    success = True
    counter = 0
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        counter += 1
        cell["execution_count"] = counter
        cell["outputs"] = []
        active_outputs = []
        stdout, stderr = io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                source = cell["source"]
                exec(compile("".join(source) if isinstance(source, list) else source,
                             f"{path.name}:cell-{counter}", "exec"), namespace)
        except Exception as exc:
            success = False
            active_outputs.append({"output_type": "error", "ename": type(exc).__name__,
                                   "evalue": str(exc), "traceback": traceback.format_exc().splitlines()})
        if stdout.getvalue():
            cell["outputs"].append({"output_type": "stream", "name": "stdout", "text": stdout.getvalue()})
        if stderr.getvalue():
            cell["outputs"].append({"output_type": "stream", "name": "stderr", "text": stderr.getvalue()})
        cell["outputs"].extend(active_outputs)
        if not success:
            break
    notebook["metadata"]["roadmap_execution"] = {
        "method": "Sequential plain Python cells; not a Jupyter kernel",
        "python": sys.version.split()[0], "success": success, "executed_code_cells": counter}
    path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"notebook": path.name, "success": success, "executed_code_cells": counter}))
    return success


if __name__ == "__main__":
    raise SystemExit(0 if execute(sys.argv[1]) else 1)
