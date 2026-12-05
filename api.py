import urllib.request
from fastapi import FastAPI

app = FastAPI(title="Python Utility Kit API")

@app.get("/")
def health():
    return {"status": "ok"}

@app.get("/check")
def check_url(url: str = "https://github.com"):
    with urllib.request.urlopen(url, timeout=5) as res:
        return {"url": url, "status": res.status}
