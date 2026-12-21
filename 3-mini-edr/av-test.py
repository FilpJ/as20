import platform

system = platform.system()

if system == "Windows":
    # Windows specifik kod
    print("Windows OS detected. Script continues..")

elif system == "Linux":
    print("Linux OS detected. this script only works on Windows.")
    exit()

elif system == "Darwin":
    print("MacOS detected. this script only works on Windows.")
    exit()
    
else:
    print(f"Unknown OS ({system}). this script only works on Windows.")
    exit()
