import platform
import hashlib
import time
import os
from pathlib import Path

GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED   = "\033[91m"
CYAN   = "\033[96m"
MAGENTA = "\033[95m"
WHITE  = "\033[97m"
RESET  = "\033[0m"

os.system('cls' if os.name == 'nt' else 'clear')
system = platform.system()
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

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

print(f"{GREEN}=" * 60)

if system == "Windows":
    print(f"[---] OS is: {system}")
else:
    print(f"{RED}[---] Wrong OS detected: ({system}). this script only works on Windows!{RESET}")
    exit()
    
print("=" * 60)

# creates a .txt file with the EICAR-string inside
Path("av_test.txt").write_text(eicar_str, encoding="utf-8")
print("[+++] av_test.txt file created...")

# Calculate the SHA-256 IOC and print a clickable link to VirusTotal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[***] EICAR SHA-256 : {sha256_hash}")
print(f"[***] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")

print("=" * 60)

time.sleep(1)
print(f"{YELLOW}\n[...] Waiting for anti-virus reaction...")
print("=" * 60)
time.sleep(3)

try:
    with open("av_test.txt", "r") as f:
        fil_innehåll = f.read()
    
    # checks if contents match EICAR-str
    if fil_innehåll == eicar_str:
        # ...
        pass

except Exception as e:
    # if error, script and AV-test works
    print("[!!!] File could not be read!")
    print("[!!!] AV has removed or quarantined the file.")
    print(f"{GREEN}\n[---] Your AV/EDR solution is working correctly and protects against known virus signatures..\n{RESET}")