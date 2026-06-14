import os
import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse

app = FastAPI(title="Instagram Hashtag Search API")

# Load API key from environment (best practice)
SCRAPE_API_KEY = "USE SCRAPE CREATOR API"

if not SCRAPE_API_KEY:
    raise RuntimeError("SCRAPE_CREATORS_API_KEY is not set in environment variables")


BASE_URL = "https://api.scrapecreators.com/v1/instagram/search/hashtag"


def format_hashtag(keyword: str) -> str:
    """
    Convert keyword into clean hashtag format:
    - remove spaces
    - remove # if user adds it
    """
    return keyword.replace("#", "").replace(" ", "").strip().lower()


@app.get("/search")
async def search_instagram_by_keyword(
    keyword: str = Query(..., description="Keyword to search Instagram posts for"),
    media_type: str = Query("all", description="all or reels"),
    date_posted: str = Query("last-week", description="last-hour, last-day, last-week, last-month, last-year"),
    cursor: str | None = None
):
    hashtag = format_hashtag(keyword)

    params = {
        "hashtag": hashtag,
        "media_type": media_type,
        "date_posted": date_posted,
    }

    if cursor:
        params["cursor"] = cursor

    headers = {
        "x-api-key": SCRAPE_API_KEY,
        "Content-Type": "application/json",
    }

    timeout = httpx.Timeout(20.0, connect=10.0)

    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.get(BASE_URL, headers=headers, params=params)

        # Handle HTTP errors
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail={
                    "message": "Failed to fetch data from ScrapeCreators API",
                    "status_code": response.status_code,
                    "response": response.text,
                },
            )

        data = response.json()

        # Validate API response structure
        if not data.get("success"):
            raise HTTPException(
                status_code=500,
                detail="API returned unsuccessful response"
            )

        posts = data.get("posts", [])

        # Optional: clean output (best practice for frontend usage)
        simplified_posts = [
            {
                "id": post.get("id"),
                "caption": post.get("caption"),
                "url": post.get("url"),
                "thumbnail": post.get("thumbnail_src"),
                "is_video": post.get("is_video"),
                "likes": post.get("like_count"),
                "comments": post.get("comment_count"),
                "taken_at": post.get("taken_at"),
                "owner": {
                    "username": post.get("owner", {}).get("username"),
                    "verified": post.get("owner", {}).get("is_verified"),
                }
            }
            for post in posts
        ]

        return JSONResponse(
            status_code=200,
            content={
                "keyword": keyword,
                "hashtag": hashtag,
                "count": len(simplified_posts),
                "cursor": data.get("cursor"),
                "posts": simplified_posts
            }
        )

    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="Request timed out while calling ScrapeCreators API")

    except httpx.RequestError as e:
        raise HTTPException(status_code=500, detail=f"Network error occurred: {str(e)}")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")