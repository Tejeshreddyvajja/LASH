from fastapi import FastAPI

from app.db.database import engine, Base
from app import models
from app.routers import admin_router, auth_router, products_router, users_router, vendors_router, orders_router, payment_router

app = FastAPI()

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)#to convert classes to tables in the database
    print("Tables Created")
    print(f"Main file: {__file__}")
    print(f"Routes count: {len(app.routes)}")
    for route in app.routes:
        print(f"Route: {route.path} ({','.join(route.methods)})")

@app.get("/")
def read_root():
    return {"message": "Lash Running"}

app.include_router(admin_router)
app.include_router(auth_router)
app.include_router(products_router)
app.include_router(users_router)
app.include_router(vendors_router)
app.include_router(orders_router)
app.include_router(payment_router)