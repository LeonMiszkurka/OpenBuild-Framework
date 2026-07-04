import os
import sys
import subprocess
import json
import ast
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
# PRE-FLIGHT CHECK
# =========================

def preflight_check():
    print("\n[OpenBuild] Running pre-flight checks...\n")

    # Python
    try:
        print("[✔] Python OK:", sys.version.split()[0])
    except:
        print("[✖] Python error")
        return False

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

    # project structure
    if not os.path.exists(MAIN_FILE):
        print(f"[✖] Missing entry file: {MAIN_FILE}")
        return False

    print("[✔] src/main.py found")

    # deps.json check (optional)
    if os.path.exists(DEPS_FILE):
        try:
            with open(DEPS_FILE, "r") as f:
                json.load(f)
            print("[✔] deps.json valid")
        except json.JSONDecodeError:
            print("[!] deps.json corrupted (ignored)")

    print("\n[OpenBuild] Pre-flight complete ✔\n")
    return True


# =========================
# IMPORT SCANNER
# =========================

def find_imports(filename):
    with open(filename, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename)

    imports = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])

        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.add(node.module.split(".")[0])

    external = []

    for module in sorted(imports):
        if module in builtin_modules:
            continue

        try:
            mod = __import__(module)
            path = getattr(mod, "__file__", None)

            if path and os.path.commonpath([stdlib_path, path]) == stdlib_path:
                continue
        except:
            pass

        external.append(module)

    return external


# =========================
# PACKAGE RESOLUTION
# =========================

PACKAGE_MAP = {
    "PIL": "Pillow",
    "yaml": "PyYAML",
    "sklearn": "scikit-learn",
    "cv2": "opencv-python",
    "bs4": "beautifulsoup4",
}


def resolve_package(dep):
    if dep in PACKAGE_MAP:
        return PACKAGE_MAP[dep]

    print("\n[OpenBuild WARNING]")
    print(f'UNKNOWN PACKAGE: "{dep}"')

    user_input = input("Enter pip package name (or Enter to skip): ")

    if not user_input.strip():
        print(f"[SKIP] {dep}")
        return None

    PACKAGE_MAP[dep] = user_input
    return user_input


# =========================
# INSTALL SYSTEM
# =========================

def install_package(pkg):
    print(f"Installing {pkg}...")

    try:
        subprocess.check_call([
            sys.executable,
            "-m",
            "pip",
            "install",
            pkg
        ])
        print(f"[✔] Installed {pkg}")
    except subprocess.CalledProcessError:
        print(f"[✖] Failed {pkg}")


def install_dependencies():
    print("\n[OpenBuild] Resolving dependencies...\n")

    deps = find_imports(MAIN_FILE)

    if not deps:
        print("[OpenBuild] No external dependencies found")
        return True

    print("[OpenBuild] Dependencies found:")
    for d in deps:
        print(" -", d)

    for dep in deps:
        pkg = resolve_package(dep)
        if pkg:
            install_package(pkg)

    return True


# =========================
# RUN APP
# =========================

def run_app():
    print("\n[OpenBuild] Launching application...\n")

    try:
        subprocess.run([sys.executable, MAIN_FILE], check=True)
    except subprocess.CalledProcessError as e:
        print("[OpenBuild] Runtime error:")
        print(e)


# =========================
# MAIN COMMAND
# =========================

def run_project():
    print("\n[OpenBuild] Run command")

    if not preflight_check():
        print("[OpenBuild] Pre-flight failed. Aborting.")
        return

    install_dependencies()

    run_app()