from fastapi import FastAPI
from src.Routes.routers import userroutes
from src.Utills.db import monoDb


app = FastAPI(
    title="This is Practice Project "
)

TodoCollections = monoDb['Todo']

app.include_router(userroutes) 