from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import News
from schemas import NewsResponse, NewsList
from utils import cache

app = FastAPI(title="News API", description="API RESTful para noticias con FastAPI", version="1.0.0")


@app.get("/")
def home():
    return {
        "mensaje": "Bienvenido a la API de Noticias",
        "estado": "Online"
    }

# Dependencia para obtener la sesión de la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/news", response_model=NewsList)
def get_news(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    """
    Obtener lista de noticias con paginación.
    Parámetros:
    - page: Número de página (por defecto 1)
    - limit: Número de elementos por página (por defecto 10)
    """
    cache_key = f"news_list_{page}_{limit}"
    if cache_key in cache:
        return cache[cache_key]

    if page < 1 or limit < 1:
        raise HTTPException(status_code=400, detail="Page and limit must be positive integers")

    offset = (page - 1) * limit
    news = db.query(News).offset(offset).limit(limit).all()
    total = db.query(News).count()

    result = NewsList(
        data=[NewsResponse(id=n.id, headline=n.headline, article_body=n.article_body, ai_image=n.ai_image) for n in news],
        total=total,
        page=page,
        limit=limit
    )

    cache[cache_key] = result
    return result

@app.get("/news/{news_id}", response_model=NewsResponse)
def get_news_by_id(news_id: int, db: Session = Depends(get_db)):
    """
    Obtener una noticia específica por ID.
    Si no existe, retorna 404.
    """
    cache_key = f"news_{news_id}"
    if cache_key in cache:
        return cache[cache_key]

    news = db.query(News).filter(News.id == news_id).first()
    if not news:
        raise HTTPException(status_code=404, detail="News not found")

    result = NewsResponse(id=news.id, headline=news.headline, article_body=news.article_body, ai_image=news.ai_image)
    cache[cache_key] = result
    return result