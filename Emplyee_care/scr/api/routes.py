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
    employees = await emp.get_all(session)
    if employees is None:
        return {"error": "No employees found"}  
    return employees

@emp_router.patch("/{empid}", response_model=UpdateEMP)
async def update_emp(
    empid: int,
    emp_update: UpdateEMP,
    session: AsyncSession = Depends(get_session)
):
    emp = Emp()
    updated_emp = await emp.update(session, empid, emp_update)
    if updated_emp is None:
        return {"error": "Employee not found"}

    return updated_emp

@emp_router.post("/", response_model=UpdateEMP)
async def create_emp(emp_create: UpdateEMP, session: AsyncSession = Depends(get_session)):
    emp = Emp()
    new_emp = await emp.create(session, emp_create)
    return new_emp

@emp_router.delete("/{empid}")
async def delete_emp(empid: int, session: AsyncSession = Depends(get_session)):
    emp = Emp()
    deleted_emp = await emp.delete(session, empid)
    if deleted_emp is None:
        return {"error": "Employee not found"}

    return {"message": "Employee deleted successfully"}