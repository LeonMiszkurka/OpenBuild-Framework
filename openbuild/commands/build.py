import sys

def parse_args(args):
    os_target = None
    build_type = "cli"

    if "--os" in args:
        os_target = args[args.index("--os") + 1]

    if "--type" in args:
        build_type = args[args.index("--type") + 1]

    return os_target, build_type


def build_project(args):
    os_target, build_type = parse_args(args)

    print("\n[OpenBuild CLI] Build Command")
    print("Target OS:", os_target)
    print("Type:", build_type)

    # THIS is where CLI hands off to FRAMEWORK (later)
    print("\n→ Passing to OpenBuild framework...")

    # placeholder hook
    # openbuild_framework.build(os=os_target, type=build_type)