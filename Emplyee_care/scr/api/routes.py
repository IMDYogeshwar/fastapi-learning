from fastapi import APIRouter, Depends
from typing import List
from sqlmodel.ext.asyncio.session import AsyncSession

from ..db.main import get_session
from ..schemas.schemas import UpdateEMP
from ..services.service import Emp

emp_router = APIRouter()

@emp_router.get("/", response_model=List[UpdateEMP])
async def get_allemp(session: AsyncSession = Depends(get_session)):
    emp = Emp()
    return await emp.get_all(session)

# @emp_router.patch("/{empid}")
# async def update_emp(
#     empid:int,
#     emp_update: updateemp
# ):
#     for emp in DB:
#         if emp["id"] == empid:
#             emp["name"] = emp_update.name
#             emp["com"] = emp_update.com
#             return emp    
