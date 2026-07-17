# 📰 News CLI App
A simple Python command-line app that fetches live news using the free NewsAPI, based on whatever topic the user types in.

## Features
- Interactive: asks you what topic you want news about
- Keeps asking for the next topic until you type "exit"
- API key kept secure using a `.env` file (never hardcoded)
## Tech Stack
- Python 3
- `requests` — to call the NewsAPI
- `python-dotenv` — to load the API key safely
## Setup
1. Clone this repo
2. Create a virtual environment and run: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your own NewsAPI key
4. Run: `python news_app.py`
## Author
Nirav Ranjan — B.Sc. CS & Data Analytics, IIT Patna
