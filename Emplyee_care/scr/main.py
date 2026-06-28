from fastapi import FastAPI
from .api.routes import emp_router
from contextlib import asynccontextmanager
from .db.main import initdb

version = "v1"

version_prefix = f"/api/{version}"


@asynccontextmanager
async def lifespan(app: FastAPI):
	await initdb()
	try:
		yield
	finally:
		return


app = FastAPI(lifespan=lifespan)

app.include_router(emp_router, prefix=f"{version_prefix}/emp", tags=["emp"])




















# from enum import Enum
# from typing import Annotated

# from fastapi import FastAPI, Query

# app = FastAPI(title="02 Path and Query Params")


# class ItemType(str, Enum):
#     book = "book"
#     gadget = "gadget"


# @app.get("/items/{item_"id"}")
# def read_item(
#     item_"id": int,
#     q: Annotated[str | None, Query(max_length=50)] = None,
#     limit: Annotated[int, Query(ge=1, le=100)] = 10,
# ):
#     return {"item_"id"": item_"id", "q": q, "limit": limit}


# @app.get("/items/{item_"id"}/type/{item_type}")
# def read_item_by_type(item_"id": int, item_type: ItemType):
#     return {"item_"id"": item_"id", "type": item_type}


# @app.get("/users/me")
# def read_current_user(skip: int = 0, limit: int = 10):
#     return {"skip": skip, "limit": limit}

