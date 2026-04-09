import requests
from bs4 import BeautifulSoup


def search_wikipedia(query):
    headers = {"User-Agent": "Mozilla/5.0"}

    # Clean query
    query_clean = query.strip().lower().replace(" ", "_")

    # Direct Wikipedia URL
    url = f"https://en.wikipedia.org/wiki/{query_clean.title()}"

    res = requests.get(url, headers=headers)

    # ❌ Page not found
    if res.status_code != 200:
        return None

    # ❌ Wikipedia "no article" page check
    if "Wikipedia does not have an article with this exact name" in res.text:
        return None

    # ✅ Strict title match
    final_title = res.url.split("/")[-1].lower()

    if final_title != query_clean:
        return None

    return res.url


def scrape_page(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)

    if res.status_code != 200:
        return "No page found"

    soup = BeautifulSoup(res.text, "html.parser")
    paragraphs = soup.find_all("p")

    clean_text = []

    for p in paragraphs:
        text = p.text.strip()

        if len(text) > 50:
            clean_text.append(text)

        if len(clean_text) == 3:
            break

    return "\n\n".join(clean_text)


def ask(query):
    url = search_wikipedia(query)

    if not url:
        return "Not found on Wikipedia"

    return scrape_page(url)