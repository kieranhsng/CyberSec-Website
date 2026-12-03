from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Website API is running!"}


@app.get("/database-test")
def database_test(db: Session = Depends(get_db)):

    result = db.execute(
        text("SELECT DATABASE()")
    ).scalar()

    return {
        "message": "Database connected successfully!",
        "database": result
    }