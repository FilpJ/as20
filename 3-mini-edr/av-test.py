#!/usr/bin/env python3
"""av-test.py - AV/EDR response test using the harmless EICAR test string (Windows only).

Exit codes: 0 = AV reacted, 1 = error / wrong OS, 2 = AV did NOT react.
"""
import hashlib
import os
import platform
import sys
import time
from pathlib import Path

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"

TEST_FILE = Path("av_test.txt")
WAIT_SECONDS = 3

# EICAR string split in two so this script itself doesn't trigger AV/ClamAV scans.
EICAR_STR = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$" + r"EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"


def divider(color: str = GREEN) -> None:
    print(f"{color}{'=' * 60}{RESET}")


def print_banner() -> None:
    print(f"""{CYAN}
    8888888888 8888888 .d8888b.        d8888 8888888b.
    888          888  d88P  Y88b      d88888 888   Y88b
    888          888  888    888     d88P888 888    888
    8888888      888  888           d88P 888 888   d88P
    888          888  888          d88P  888 8888888P"
    888          888  888    888  d88P   888 888 T88b
    888          888  Y88b  d88P d8888888888 888  T88b
    8888888888 8888888 "Y8888P" d88P     888 888   T88b

    {WHITE}[---------- ANTIVIRUS TEST-FILE GENERATOR ---------]{RESET}
""")


def check_os() -> None:
    """Abort unless running on Windows."""
    system = platform.system()
    divider()
    if system != "Windows":
        print(f"{RED}[---] Wrong OS detected: {system}. This script only works on Windows!{RESET}")
        sys.exit(1)
    print(f"{GREEN}[---] OS is: {system}{RESET}")
    divider()


def create_test_file() -> bool:
    """Write the EICAR string to disk. Returns False if the write itself failed."""
    try:
        TEST_FILE.write_text(EICAR_STR, encoding="utf-8")
    except OSError as e:
        print(f"{RED}[!!!] Could not write {TEST_FILE}: {e}")
        print(f"[!!!] AV may have blocked the write instantly, or permissions are missing.{RESET}")
        return False
    print(f"{GREEN}[+++] {TEST_FILE} created...{RESET}")
    return True


def print_ioc() -> None:
    """Print the SHA-256 IOC and a VirusTotal link."""
    sha256_hash = hashlib.sha256(EICAR_STR.encode("utf-8")).hexdigest()
    print(f"{GREEN}[***] EICAR SHA-256 : {sha256_hash}")
    print(f"[***] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}{RESET}")


def av_reacted() -> bool:
    """True if the file was removed/quarantined (unreadable), False if still intact."""
    try:
        content = TEST_FILE.read_text(encoding="utf-8")
    except OSError:  # FileNotFoundError / PermissionError after quarantine
        print(f"{YELLOW}[!!!] File could not be read!")
        print("[!!!] AV has removed or quarantined the file.")
        print(f"{GREEN}\n[---] Your AV/EDR solution is working correctly and protects against known virus signatures.\n{RESET}")
        return True

    if content == EICAR_STR:
        print(f"{RED}[!!!] File is still there and unchanged - AV/EDR did NOT react.")
        print(f"[!!!] Check that real-time protection is enabled.{RESET}")
    else:
        print(f"{YELLOW}[???] File exists but its content was modified (AV may have cleaned it).{RESET}")
    TEST_FILE.unlink(missing_ok=True)  # clean up our own test file
    return False


def main() -> None:
    os.system("cls")
    print_banner()
    check_os()

    if not create_test_file():
        sys.exit(1)
    print_ioc()
    divider()

    print(f"{YELLOW}\n[...] Waiting for anti-virus reaction...{RESET}")
    divider()
    time.sleep(WAIT_SECONDS)

    sys.exit(0 if av_reacted() else 2)


if __name__ == "__main__":
    main()
