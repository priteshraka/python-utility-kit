import os
import sys

def scan_folder(path="."):
    counts = {}
    for f in os.listdir(path):
        if os.path.isfile(os.path.join(path, f)):
            ext = os.path.splitext(f)[1].lower() or "no_ext"
            counts[ext] = counts.get(ext, 0) + 1
    for ext, total in counts.items():
        print(f"{ext}: {total}")

target = sys.argv[1] if len(sys.argv) > 1 else "."
scan_folder(target)