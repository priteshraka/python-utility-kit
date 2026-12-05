# import os
# def scan_folder(path="."):
#     files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
#     print(f"Found {len(files)} file(s): {', '.join(files)}")
# scan_folder()

import os
def scan_folder(path="."):
    counts = {}
    for f in os.listdir(path):
        if os.path.isfile(os.path.join(path, f)):
            ext = os.path.splitext(f)[1].lower() or "no_ext"
            counts[ext] = counts.get(ext, 0) + 1
    print(counts)

scan_folder()