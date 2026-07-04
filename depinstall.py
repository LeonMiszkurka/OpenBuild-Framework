import json
import subprocess
import sys

DEPS_FILE = "deps.json"

# 🔥 Map Python import names → real pip package names
PACKAGE_MAP = {
    "PIL": "Pillow",
    "yaml": "PyYAML",
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "bs4": "beautifulsoup4",
}

def install_package(package):
    print(f"Installing {package}...")

    try:
        subprocess.check_call([
            sys.executable,
            "-m",
            "pip",
            "install",
            package
        ])
        print(f"[✔] Installed {package}")

    except subprocess.CalledProcessError:
        print(f"[✖] Failed to install {package}")


def main():
    # Load dependency file
    try:
        with open(DEPS_FILE, "r") as f:
            data = json.load(f)
            deps = data.get("dependencies", [])
    except FileNotFoundError:
        print("[OpenBuild] deps.json not found")
        return

    if not deps:
        print("[OpenBuild] No dependencies found")
        return

    print("\n[OpenBuild] Installing dependencies...\n")

    for dep in deps:
        package_name = PACKAGE_MAP.get(dep, dep)
        install_package(package_name)

    print("\n[OpenBuild] Dependency installation complete ✔")


if __name__ == "__main__":
    main()