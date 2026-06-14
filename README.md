📸 Instagram Hashtag Search API (FastAPI)

A simple and efficient FastAPI-based backend that fetches Instagram posts using hashtags via the ScrapeCreators API. It supports filtering by media type, date range, and pagination.

🚀 Features
🔎 Search Instagram posts by keyword (converted to hashtag)
🎥 Filter by media type (all, reels)
📅 Filter by date range (last-hour, last-day, last-week, etc.)
📄 Pagination support using cursor
⚡ Async HTTP requests using httpx
🧹 Cleaned and simplified API response for frontend use
🛡️ Proper error handling and timeout handling
📦 Tech Stack
Python 3.10+
FastAPI
httpx
ScrapeCreators API

Installation
1. Clone the repository
git clone https://github.com/your-username/instagram-hashtag-api.git
2. Install dependencies
pip install fastapi uvicorn httpx
Set your API key securely:
 Direct in code 
SCRAPE_API_KEY = "YOUR_API_KEY"
▶️ Run the Server
uvicorn main:app
Server will start at:

http://127.0.0.1:8000/docs
