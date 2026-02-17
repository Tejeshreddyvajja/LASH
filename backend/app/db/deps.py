from app.db.database import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db# to keep the connection open until the request is finished
    finally:
        db.close()