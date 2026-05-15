from pydantic import BaseModel

class NewsBase(BaseModel):
    headline: str
    article_body: str
    ai_image: str | None = None

class NewsResponse(NewsBase):
    id: int

class NewsList(BaseModel):
    data: list[NewsResponse]
    total: int
    page: int
    limit: int