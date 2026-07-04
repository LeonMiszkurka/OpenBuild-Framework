import os
import sys
import subprocess
import ast
import json
import sysconfig

# =========================
# PATHS
# =========================

PROJECT_ROOT = os.getcwd()
MAIN_FILE = os.path.join(PROJECT_ROOT, "src", "main.py")
DEPS_FILE = os.path.join(PROJECT_ROOT, "deps.json")

stdlib_path = sysconfig.get_paths()["stdlib"]
builtin_modules = set(sys.builtin_module_names)

# =========================
# PRE-FLIGHT
# =========================

def preflight_check():
    print("\n[OpenBuild] Pre-flight checks...\n")

    # Python
    print("[✔] Python:", sys.version.split()[0])

    # pip
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "--version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        print("[✔] pip OK")
    except:
        print("[✖] pip not working")
        return False

    # file check
    if not os.path.exists(MAIN_FILE):
        print("[✖] src/main.py not found")
        return False

    print("[✔] src/main.py found")

    print("\n[OpenBuild] Pre-flight complete ✔\n")
    return True


# =========================
# IMPORT SCANNER
# =========================

def find_imports(file):
    with open(file, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), file)

    imports = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for n in node.names:
                imports.add(n.name.split(".")[0])

        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module.split(".")[0])

    external = []

    for mod in sorted(imports):
        if mod in builtin_modules:
            continue

        try:
            m = __import__(mod)
            path = getattr(m, "__file__", None)

            if path and os.path.commonpath([stdlib_path, path]) == stdlib_path:
                continue
        except:
            pass

        external.append(mod)

    return external


# =========================
# DEP INSTALLER (SIMPLE)
# =========================

PACKAGE_MAP = {
    "PIL": "Pillow",
    "yaml": "PyYAML",
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "bs4": "beautifulsoup4",
}


def install(pkg):
    print(f"Installing {pkg}...")

    try:
        subprocess.check_call([
            sys.executable,
            "-m",
            "pip",
            "install",
            pkg
        ])
        print(f"[✔] {pkg} installed")
    except subprocess.CalledProcessError:
        print(f"[✖] failed to install {pkg}")


def resolve(dep):
    if dep in PACKAGE_MAP:
        return PACKAGE_MAP[dep]

    print(f'\n[OpenBuild] UNKNOWN PACKAGE: "{dep}"')
    choice = input("Enter pip package name (or Enter to skip): ")

    if not choice.strip():
        print(f"[SKIP] {dep}")
        return None

    PACKAGE_MAP[dep] = choice
    return choice


def install_deps():
    print("\n[OpenBuild] Dependency scan...\n")

    deps = find_imports(MAIN_FILE)

    if not deps:
        print("[OpenBuild] No dependencies found")
        return True

    print("[OpenBuild] Found:")
    for d in deps:
        print(" -", d)

    for d in deps:
        pkg = resolve(d)
        if pkg:
            install(pkg)

    return True


# =========================
# RUN APP
# =========================

def run_app():
    print("\n[OpenBuild] Running app...\n")

    try:
        subprocess.run([sys.executable, MAIN_FILE], check=True)
    except subprocess.CalledProcessError as e:
        print("\n[OpenBuild] Runtime error:")
        print(e)


# =========================
# MAIN ENTRY
# =========================

def run_project():
    print("\n[OpenBuild] Run command")

    if not preflight_check():
        print("[OpenBuild] Aborted")
        return

    install_deps()
    run_app()


if __name__ == "__main__":
    run_project()