from fastapi import FastAPI
from .database import Base, engine
from .routers import auth_routes, transaction_routes, summary_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Tracker Backend API")
app.include_router(auth_routes.router)
app.include_router(transaction_routes.router)
app.include_router(summary_routes.router)

@app.get("/")
def home():
    return {"msg": "Finance API Running"}
