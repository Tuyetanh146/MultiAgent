import os
import subprocess
import sys
import tempfile


def run_code(code, tests, timeout=5):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "solution.py")
        with open(path, "w", encoding="utf-8") as f:
            f.write(code + "\n\n" + tests)
        env = {k: v for k, v in os.environ.items() if k != "GEMINI_API_KEY"}
        env["PYTHONIOENCODING"] = "utf-8"
        try:
            r = subprocess.run([sys.executable, path], capture_output=True, text=True,
                               encoding="utf-8", timeout=timeout, env=env, cwd=folder)
        except subprocess.TimeoutExpired:
            return False, "Timeout: code chạy quá lâu"
        return r.returncode == 0, r.stderr or r.stdout or "OK"