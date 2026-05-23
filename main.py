from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from src.Routes.routers import userroutes
from src.Config.db import monoDb


app = FastAPI(
    title="This is Practice Project "
)
app.add_middleware(
    SessionMiddleware,
    secret_key="mysecret"
)

TodoCollections = monoDb['Todo']

app.include_router(userroutes) 