import sys

from openbuild.commands.create import create_project
from openbuild.commands.build import build_project
from openbuild.commands.run import run_project

def main():
    args = sys.argv[1:]

    if not args:
        print("OpenBuild CLI (obf)")
        print("create | build | run")
        return

    cmd = args[0]

    if cmd == "create":
        create_project(args[1])

    elif cmd == "build":
        build_project(args[1:])

    elif cmd == "run":
        run_project()

    else:
        print("Unknown command:", cmd)