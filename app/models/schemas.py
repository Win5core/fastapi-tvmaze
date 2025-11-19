from pydantic import BaseModel
from typing import Optional, List


class ShowResult(BaseModel):
    id: int
    name: str
    summary: Optional[str] = None
    image: Optional[str] = None
    premiered: Optional[str] = None
    genres: List[str] = []
    rating: Optional[float] = None
    url: Optional[str] = None

