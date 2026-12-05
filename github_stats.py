import json
import urllib.request

def get_repo_info(user="priteshraka", repo="python-utility-kit"):
    url = f"https://api.github.com/repos/{user}/{repo}"
    with urllib.request.urlopen(url) as res:
        data = json.loads(res.read().decode())
        print(f"Repo: {data['full_name']} | Stars: {data['stargazers_count']} | Open Issues: {data['open_issues_count']}")

get_repo_info()
