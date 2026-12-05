import os

def scan_folder(path="."):
    files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
    print(f"Found {len(files)} file(s): {', '.join(files)}")

scan_folder()