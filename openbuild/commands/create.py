import os
import json

# =========================
# DEFAULT FILES
# =========================

HELLO_MAIN = """import time

def main():
    print("\\n====================")
    print("  OpenBuild App")
    print("====================\\n")

    print("[✔] App started")
    time.sleep(0.3)

    for i in range(1, 6):
        print(f"Running step {i}/5")
        time.sleep(0.2)

    print("\\n[✔] Hello World Complete!")

if __name__ == "__main__":
    main()
"""

RUN_FILE = """import os
import sys
import subprocess
import ast
import sysconfig

PROJECT_ROOT = os.getcwd()
MAIN_FILE = os.path.join(PROJECT_ROOT, "src", "main.py")

def run_project():
    print("\\n[OpenBuild] Running project...\\n")

    if not os.path.exists(MAIN_FILE):
        print("[ERROR] src/main.py not found")
        return

    subprocess.run([sys.executable, MAIN_FILE], check=True)


if __name__ == "__main__":
    run_project()
"""

DEPINSTALL_FILE = """import sys
import subprocess
import json

PACKAGE_MAP = {
    "PIL": "Pillow",
    "yaml": "PyYAML",
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "bs4": "beautifulsoup4",
}

def install(pkg):
    print(f"Installing {pkg}...")
    subprocess.call([sys.executable, "-m", "pip", "install", pkg])

with open("deps.json") as f:
    deps = json.load(f)["dependencies"]

for dep in deps:
    pkg = PACKAGE_MAP.get(dep, dep)
    install(pkg)
"""

BUILD_JSON_TEMPLATE = {
    "app_name": "",
    "org": "",
    "version": "0.0.1-alpha",
    "entry": "src/main.py"
}

DEPS_JSON = {
    "dependencies": []
}

DEPS_LOCK = {
    "locked": []
}


# =========================
# CREATE PROJECT
# =========================

def create_project(name):
    print("\n[OpenBuild] Project Creator\n")

    if os.path.exists(name):
        print("[ERROR] Folder already exists")
        return

    app_name = input("App name: ")
    org = input("Org name: ")

    # folders
    os.makedirs(f"{name}/src")

    # =========================
    # main.py
    # =========================
    with open(f"{name}/src/main.py", "w") as f:
        f.write(HELLO_MAIN)

    # =========================
    # run.py
    # =========================
    with open(f"{name}/run.py", "w") as f:
        f.write(RUN_FILE)

    # =========================
    # depinstall.py
    # =========================
    with open(f"{name}/depinstall.py", "w") as f:
        f.write(DEPINSTALL_FILE)

    # =========================
    # build.json
    # =========================
    BUILD_JSON_TEMPLATE["app_name"] = app_name
    BUILD_JSON_TEMPLATE["org"] = org

    with open(f"{name}/build.json", "w") as f:
        json.dump(BUILD_JSON_TEMPLATE, f, indent=4)

    # =========================
    # deps.json
    # =========================
    with open(f"{name}/deps.json", "w") as f:
        json.dump(DEPS_JSON, f, indent=4)

    # =========================
    # deps.lock
    # =========================
    with open(f"{name}/deps.lock", "w") as f:
        json.dump(DEPS_LOCK, f, indent=4)

    print("\n[✔] Project created successfully!")
    print(f"[OpenBuild] cd {name} && python run.py\n")