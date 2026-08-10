from fastapi import FastAPI

from models import Base
from database import engine

from routes import admin

application  = FastAPI()
application.include_router(admin.admin_routes)

# Dastur ishga tushganda barcha jadvallarni yaratib beradi 
Base.metadata.create_all(bind=engine)

@application.get("/")
def welcome_page():
    return {"message":"Welcome to our Blog !"}

