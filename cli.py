import argparse
import urllib.request

def check(url):
    with urllib.request.urlopen(url, timeout=5) as res:
        print(f"{url} -> {res.status}")

parser = argparse.ArgumentParser(description="Python Utility Kit CLI")
sub = parser.add_subparsers(dest="cmd", required=True)

p_check = sub.add_parser("check", help="Check if a URL is up")
p_check.add_argument("--url", default="https://github.com")

args = parser.parse_args()
if args.cmd == "check":
    check(args.url)
