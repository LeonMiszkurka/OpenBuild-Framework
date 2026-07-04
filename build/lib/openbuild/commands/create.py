import os
import json
import time

def bar(text):
    print("\n" + text)
    for _ in range(30):
        print("█", end="", flush=True)
        time.sleep(0.01)
    print(" DONE")


def create_project(name):
    root = os.path.join(os.getcwd(), name)

    if os.path.exists(root):
        print("Project already exists")
        return

    bar("Creating project")

    os.makedirs(root)
    os.makedirs(os.path.join(root, ".openbuild/cache"), exist_ok=True)
    os.makedirs(os.path.join(root, ".openbuild/logs"), exist_ok=True)
    os.makedirs(os.path.join(root, "src"), exist_ok=True)
    os.makedirs(os.path.join(root, "build"), exist_ok=True)

    bar("Writing files")

    build_json = {
        "name": name,
        "version": "1.0.0",
        "language": "python",
        "entry": "src/main.py",
        "type": "cli"
    }

    with open(os.path.join(root, "build.json"), "w") as f:
        json.dump(build_json, f, indent=4)

    with open(os.path.join(root, "src/main.py"), "w") as f:
        f.write('print("Hello OpenBuild!")')

    print("\n✔ Created:", name)