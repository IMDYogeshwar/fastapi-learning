from fastapi import FastAPI, HTTPException, Header
from typing import Annotated
from pydantic import BaseModel



app = FastAPI(
    title="01 Getting Started",
    description="Your first FastAPI application",
    version="0.1.0",
)


class User(BaseModel):
     name:str
     company:str
     dep:str

fK_DB = {
    1001: User(name="yogi", company = "BBD", dep = "IT")    
}

@app.get("/{empid}")
def read_root(
    empid:int,
    name:str = None,
    dep:bool = False,
    company:bool = False,
    auth: Annotated[str | None, Header()] = None
):
    # if auth in (None , ""):
    #     raise HTTPException(status_code = 401, detail = "Unauthorized")
    if empid not in fK_DB:
        raise HTTPException(status_code = 404, detail = "Not found")
    
    result = {
          "empid" : empid,
          "name" : fK_DB[1001].name
    }

    if company:
            result["company"] = fK_DB[1001].company
    if dep:
         result["dep"] = fK_DB[1001].dep

    return result   

