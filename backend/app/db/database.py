from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import DATABASE_URL

engine = create_engine(DATABASE_URL)#to create engine

SessionLocal = sessionmaker(#to create session
    autocommit=False,#to avoid auto commit
    autoflush=False,#to avoid auto flush
    bind=engine
)
Base = declarative_base()