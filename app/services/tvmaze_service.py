import httpx
from typing import List, Dict, Any
from app.models.schemas import ShowResult


class TVMazeService:
    BASE_URL = "https://api.tvmaze.com"
    
    async def search_shows(self, query: str) -> List[Dict[str, Any]]:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.BASE_URL}/search/shows",
                params={"q": query}
            )
            response.raise_for_status()
            data = response.json()
            
            # Format the results
            results = []
            for item in data:
                show = item.get("show", {})
                results.append({
                    "id": show.get("id"),
                    "name": show.get("name"),
                    "summary": show.get("summary", "No summary available"),
                    "image": show.get("image", {}).get("medium") if show.get("image") else None,
                    "premiered": show.get("premiered"),
                    "genres": show.get("genres", []),
                    "rating": show.get("rating", {}).get("average"),
                    "url": show.get("url")
                })
            
            return results
