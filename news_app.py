"""
News CLI App
------------
A simple command-line application that fetches live news headlines
using the free NewsAPI (https://newsapi.org).

Author: Nirav Ranjan
GitHub: github.com/niravranjan
"""

import os
import sys
from datetime import datetime

import requests
from dotenv import load_dotenv

# Load variables from a local .env file (if present) into the environment.
# This keeps the API key out of the source code — a basic security practice.
load_dotenv()

BASE_URL = "https://newsapi.org/v2"


def get_api_key() -> str:
    """
    Read the NewsAPI key from an environment variable.
    We never hardcode the key in the script itself, so the code stays
    safe to push publicly to GitHub.
    """
    api_key = os.environ.get("NEWS_API_KEY")
    if not api_key:
        print("Error: NEWS_API_KEY not set.")
        print("Create a .env file (see .env.example) and add your key there.")
        sys.exit(1)
    return api_key


def fetch_top_headlines(api_key: str, country: str = "in", category: str = None, page_size: int = 10) -> list:
    """
    Call NewsAPI's /top-headlines endpoint.
    Returns a list of article dictionaries, or an empty list on failure.
    """
    url = f"{BASE_URL}/top-headlines"
    params = {
        "apiKey": api_key,
        "country": country,
        "pageSize": page_size,
    }
    if category:
        params["category"] = category

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  # Raises an error for 4xx/5xx responses
        data = response.json()
        return data.get("articles", [])
    except requests.exceptions.RequestException as error:
        print(f"Error fetching top headlines: {error}")
        return []


def search_news(api_key: str, keyword: str, page_size: int = 10) -> list:
    """
    Call NewsAPI's /everything endpoint to search articles by keyword.
    Useful when the user wants news about a specific topic, not just
    top headlines for a country.
    """
    url = f"{BASE_URL}/everything"
    params = {
        "apiKey": api_key,
        "q": keyword,
        "pageSize": page_size,
        "sortBy": "publishedAt",
        "language": "en",
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("articles", [])
    except requests.exceptions.RequestException as error:
        print(f"Error searching news: {error}")
        return []


def display_articles(articles: list) -> None:
    """
    Print a clean, readable list of articles in the terminal.
    Kept separate from the fetching logic so that later we could swap
    this out for a GUI, a web page, or a file export without touching
    the API code at all.
    """
    if not articles:
        print("\nNo articles found. Try a different category or keyword.\n")
        return

    print("\n" + "=" * 70)
    for idx, article in enumerate(articles, start=1):
        title = article.get("title", "No title available")
        source = article.get("source", {}).get("name", "Unknown source")
        published = article.get("publishedAt", "Unknown date")
        url = article.get("url", "No link")

        print(f"{idx}. {title}")
        print(f"   Source: {source}  |  Published: {published}")
        print(f"   Link: {url}")
        print("-" * 70)

    print(f"Total articles shown: {len(articles)}")
    print("=" * 70 + "\n")


def ask_topic() -> str:
    """
    Ask the user what they want news about. Keeps asking until the
    user types something (or 'exit'/'quit' to stop the app).
    """
    topic = input("\n📌 Aap kis baare mein news jaanna chahte hain? "
                  "(exit/quit likh kar band karein): ").strip()
    return topic


def run_interactive_session() -> None:
    """
    Runs the app like a simple chat loop:
    1. Ask the user for a topic
    2. Fetch and show matching news
    3. Ask again for the next topic — repeat until user exits
    """
    api_key = get_api_key()

    print("=" * 70)
    print(" Welcome to the News CLI App — powered by NewsAPI")
    print("=" * 70)

    while True:
        topic = ask_topic()

        if topic.lower() in ("exit", "quit", ""):
            print("\nApp band ho raha hai. Dhanyavaad! 👋\n")
            break

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\nFetching news about '{topic}' at {timestamp}...")

        articles = search_news(api_key, topic, page_size=10)
        display_articles(articles)
        # Loop continues automatically -> ask_topic() runs again,
        # this is what gives the "next news kis baare mein?" behaviour.


if __name__ == "__main__":
    run_interactive_session()