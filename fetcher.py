import json, time
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor

URLS = [
    "https://example.com", "https://www.python.org", "https://www.wikipedia.org",
    "https://github.com", "https://www.mozilla.org", "https://news.ycombinator.com",
    "https://www.bbc.com",
    "https://httpbin.org/status/404",                  
    "https://randombsss4.com"]   
def extract_title(html):
    tag = BeautifulSoup(html, "html.parser").title
    return (tag.get_text(strip=True) if tag else "") or None

def fetch_title(url):
    start, title, error = time.perf_counter(), None, None
    try:
        r = requests.get(url, timeout=5, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        title = extract_title(r.text)
    except Exception as e:
        error = f"{type(e).__name__}: {str(e)[:80]}"
    return {"url": url, "title": title, "error": error,
            "ms": round((time.perf_counter() - start) * 1000)}

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=len(URLS)) as ex:
        print(json.dumps(list(ex.map(fetch_title, URLS)), indent=2))