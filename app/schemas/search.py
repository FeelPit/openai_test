from pydantic import BaseModel

class SearchRequest(BaseModel):
    query:str

class SearchResult(BaseModel):
    id: str
    score: float

class SearchResponse(BaseModel):
    results: list[SearchResult]
    answer: str