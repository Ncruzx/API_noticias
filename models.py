from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON
from sqlalchemy.sql import func
from database import Base

class News(Base):
    __tablename__ = "news"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(Text, nullable=True)
    headline = Column(Text, nullable=False)
    description = Column(Text, nullable=False)
    article_body = Column(Text, nullable=False)
    image = Column(JSON, nullable=False)
    keywords = Column(JSON, nullable=False)
    date_published = Column(DateTime(timezone=True), nullable=True)
    date_modified = Column(DateTime(timezone=True), nullable=True)
    language = Column(String(10), nullable=True)
    author = Column(JSON, nullable=True)
    publisher = Column(JSON, nullable=True)
    has_part = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=True, server_default=func.now())
    updated_at = Column(DateTime(timezone=True), nullable=True, onupdate=func.now())
    ttl_day = Column(Integer, nullable=False, default=31)
    source_url_canonical = Column(Text, nullable=True)
    source_url_hash = Column(String(64), nullable=True)
    instagram_text = Column(Text, nullable=True)
    facebook_text = Column(Text, nullable=True)
    news_origin = Column(String(50), nullable=False, default='Generated')
    prepared_for_send = Column(Boolean, nullable=False, default=True)
    sent_to_instagram = Column(Boolean, nullable=False, default=False)
    sent_to_facebook = Column(Boolean, nullable=False, default=False)
    sent_to_newspaper = Column(Boolean, nullable=False, default=False)
    ai_image = Column(Text, nullable=True)   