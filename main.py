import subprocess

TOOLS = {
    "1": ("Scan folder stats", ["python", "folder-stats.py"]),
    "2": ("Check URLs", ["python", "url-checker.py"]),
}

print("1: Scan folder stats | 2: Check URLs")
choice = input("Pick a tool (1 or 2): ").strip()

if choice in TOOLS:
    subprocess.run(TOOLS[choice][1])
else:
    print("Invalid choice.")