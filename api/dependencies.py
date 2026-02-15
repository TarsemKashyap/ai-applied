from typing import Annotated
from fastapi import Header,HTTPException

async def get_token_header(x_token: Annotated[str, Header()]):
    if x_token != "11":
        raise HTTPException(status_code=400, detail="X-Token header invalid")

async def get_query_token(token: Annotated[str, Header()]):
    if token != "1":
        raise HTTPException(status_code=400, detail="No Jessica token provided")