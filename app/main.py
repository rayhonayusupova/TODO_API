from fastapi import FastAPI
from app.apis import auth_apis, me_api,todo_api

app=FastAPI()

app.include_router(auth_apis.router)
app.include_router(me_api.router)
app.include_router(todo_api.router)