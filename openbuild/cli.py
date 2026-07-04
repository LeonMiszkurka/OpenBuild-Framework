import sys

from openbuild.commands.run import run_project
from openbuild.commands.doctor import doctor


def main():
    args = sys.argv[1:]

    # =========================
    # NO COMMAND PROVIDED
    # =========================
    if not args:
        print("\nOpenBuild CLI (obf)")
        print("----------------------")
        print("Commands:")
        print("  run     → run project")
        print("  doctor  → system health check\n")
        return

    cmd = args[0]

    # =========================
    # RUN COMMAND
    # =========================
    if cmd == "run":
        run_project()

    # =========================
    # DOCTOR COMMAND
    # =========================
    elif cmd == "doctor":
        doctor()

    # =========================
    # UNKNOWN COMMAND
    # =========================
    else:
        print("\n[OpenBuild] Unknown command:", cmd)
        print("Available commands: run, doctor\n")


if __name__ == "__main__":
    main()