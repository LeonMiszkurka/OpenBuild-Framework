print("[OpenBuild Test] UNKNOWN PACKAGE RESOLUTION TEST\n")

# =========================
# NORMAL IMPORTS (should work)
# =========================
import os
import sys
import json
import time

print("[✔] Core imports OK")

# =========================
# REAL VALID DEP (should auto install if missing)
# =========================
try:
    import requests
    print("[✔] requests imported")
except ImportError:
    print("[!] requests missing (OpenBuild should install it)")

# =========================
# UNKNOWN PACKAGE TEST (IMPORTANT)
# =========================
# This is INTENTIONALLY fake to trigger your resolver

try:
    import fake_super_lib_123
    print("[✔] fake_super_lib_123 imported (unexpected)")
except ImportError:
    print("[!] fake_super_lib_123 missing (this is expected)")

# =========================
# ANOTHER EDGE CASE
# =========================
try:
    import ultra_magic_http_client
    print("[✔] ultra_magic_http_client imported")
except ImportError:
    print("[!] ultra_magic_http_client missing (should trigger UNKNOWN PACKAGE prompt)")

# =========================
# FINAL TEST LOGIC
# =========================

print("\n[OpenBuild Test] Running final check...\n")

data = {"status": "testing", "ok": True}

time.sleep(0.2)

print("[✔] Test complete")
print(data)