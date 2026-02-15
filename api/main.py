from fastapi import FastAPI,Depends
from .dependencies import get_query_token, get_token_header
from .routers import student

app = FastAPI()
app.include_router(student.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}