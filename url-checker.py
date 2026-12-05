import urllib.request

def check_url(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as res:
            print(f"{url} -> UP ({res.status})")
    except Exception as e:
        print(f"{url} -> DOWN ({e})")

check_url("https://github.com")
check_url("https://interactai.in")