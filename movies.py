import requests
from bs4 import BeautifulSoup
import json
import pandas as pd

url = "https://www.imdb.com/chart/top/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(url, headers=headers, timeout=10)

if response.status_code != 200:
    raise Exception(f"Failed to fetch page: {response.status_code}")

soup = BeautifulSoup(response.text, "html.parser")

json_text = soup.find("script", id="_NEXT_DATA_").string
data = json.loads(json_text)

movies = data["props"]["pageProps"]["pageData"]["chartTitles"]["edges"]

results = []

for movie in movies:
    node = movie["node"]
    results.append({
        "Movie Title": node["titleText"]["text"],
        "Release Year": node["releaseYear"]["year"],
        "IMDb Rating": node["ratingsSummary"]["aggregateRating"]
    })

df = pd.DataFrame(results)
df.to_csv("imdb_top_250_movies.csv", index=False, encoding="utf-8")

print(df.head(10))

print(f"Successfully scraped {len(df)} movies")
