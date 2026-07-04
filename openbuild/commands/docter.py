import os
import sys
import json
import subprocess

PROJECT_ROOT = os.getcwd()
MAIN_FILE = os.path.join(PROJECT_ROOT, "src", "main.py")
DEPS_FILE = os.path.join(PROJECT_ROOT, "deps.json")


def doctor():
    print("\n[OpenBuild Doctor] System Health Check\n")

    # Python
    print("Python:", sys.version.split()[0])

    # pip
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "--version"],
            stdout=subprocess.DEVNULL
        )
        print("[✔] pip working")
    except:
        print("[✖] pip broken")

    # project structure
    print("\nProject structure:")

    if os.path.exists(MAIN_FILE):
        print("[✔] src/main.py")
    else:
        print("[✖] src/main.py missing")

    if os.path.exists(DEPS_FILE):
        try:
            with open(DEPS_FILE) as f:
                json.load(f)
            print("[✔] deps.json valid")
        except:
            print("[✖] deps.json corrupted")
    else:
        print("[!] deps.json missing")

    # venv check (basic heuristic)
    if hasattr(sys, "real_prefix") or (hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix):
        print("[✔] virtual environment active")
    else:
        print("[!] not in virtual environment (recommended)")

    print("\n[OpenBuild Doctor] Done ✔\n")