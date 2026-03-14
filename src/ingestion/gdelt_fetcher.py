import pandas as pd
import requests
from datetime import datetime, timedelta
import time

def fetch_reddit_posts(query: str, limit: int = 50) -> pd.DataFrame:
    """Fetch posts from Reddit using their free JSON API."""
    headers = {"User-Agent": "TruthGrid/1.0"}
    url = f"https://www.reddit.com/search.json"
    params = {"q": query, "sort": "new", "limit": limit, "type": "link"}
    
    try:
        r = requests.get(url, headers=headers, params=params, timeout=10)
        posts = r.json()["data"]["children"]
        records = []
        for p in posts:
            d = p["data"]
            records.append({
                "id": d["id"],
                "title": d["title"],
                "text": d.get("selftext", d["title"]),
                "score": d["score"],
                "created_utc": datetime.fromtimestamp(d["created_utc"]).strftime("%Y-%m-%d %H:%M:%S"),
                "url": d.get("url", ""),
                "source": d.get("subreddit", "reddit"),
                "platform": "reddit"
            })
        return pd.DataFrame(records)
    except Exception as e:
        print(f"Error fetching Reddit data: {e}")
        return pd.DataFrame()

def create_sample_dataset() -> pd.DataFrame:
    """Create a sample misinformation dataset for testing."""
    data = [
        {"id": "1", "title": "Scientists confirm climate summit reached historic agreement", "text": "Scientists confirm climate summit reached historic agreement to cut emissions by 50% by 2030.", "score": 100, "created_utc": "2024-11-01 10:00:00", "url": "", "source": "news_outlet", "platform": "news"},
        {"id": "2", "title": "Climate deal cuts emissions in HALF by 2030!!", "text": "Climate deal cuts emissions in HALF by 2030!! World leaders agree to massive changes.", "score": 500, "created_utc": "2024-11-02 12:00:00", "url": "", "source": "viral_account", "platform": "twitter"},
        {"id": "3", "title": "They want to BAN all cars by 2030", "text": "The globalists at the climate summit want to BAN all cars and beef by 2030. This is the great reset!", "score": 2000, "created_utc": "2024-11-03 15:00:00", "url": "", "source": "conspiracy_blog", "platform": "reddit"},
        {"id": "4", "title": "Climate summit bans cars and meat confirmed", "text": "Confirmed: climate summit has voted to ban all cars and meat consumption worldwide starting 2030.", "score": 5000, "created_utc": "2024-11-04 09:00:00", "url": "", "source": "fake_news_site", "platform": "news"},
        {"id": "5", "title": "UN climate summit agrees on emission targets", "text": "The UN climate summit has agreed on new emission reduction targets, with countries pledging to reduce carbon output.", "score": 200, "created_utc": "2024-11-01 08:00:00", "url": "", "source": "reuters", "platform": "news"},
        {"id": "6", "title": "Climate agreement will destroy economy says expert", "text": "A new climate agreement will destroy the economy and cost millions of jobs according to industry experts.", "score": 800, "created_utc": "2024-11-02 16:00:00", "url": "", "source": "opinion_blog", "platform": "reddit"},
        {"id": "7", "title": "BREAKING: Climate deal will end farming as we know it", "text": "BREAKING: The secret climate deal will end all traditional farming by 2035. Farmers outraged!", "score": 3000, "created_utc": "2024-11-03 11:00:00", "url": "", "source": "alarmist_news", "platform": "twitter"},
    ]
    return pd.DataFrame(data)

if __name__ == "__main__":
    print("Fetching data from Reddit...")
    df_reddit = fetch_reddit_posts("climate summit misinformation", limit=30)
    
    print("Loading sample dataset...")
    df_sample = create_sample_dataset()
    
    # Combine both
    if not df_reddit.empty:
        df = pd.concat([df_sample, df_reddit], ignore_index=True)
    else:
        df = df_sample
    
    df.to_csv("data/raw/articles.csv", index=False)
    print(f"✅ Dataset ready with {len(df)} records")
    print(df[["title", "platform", "created_utc"]].to_string())