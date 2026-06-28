from datetime import datetime

from sqlmodel import desc, select
from sqlmodel.ext.asyncio.session import AsyncSession

from ..models.model import Employee

class Emp:

    async def get_all(self, session: AsyncSession):
        statement = select(Employee).order_by(desc(Employee.id))
        result = await session.execute(statement)

        return result.scalars().all()

    async def update(self, session: AsyncSession, empid: int, emp_update):
        emp = await self.get_employee(session, empid)

        if emp is None:
            return None
        else:
            new_emp = emp_update.dict(exclude_unset=True)

        for key, value in new_emp.items():
            setattr(emp, key, value)

        session.add(emp)
        await session.commit()
        await session.refresh(emp)

        return emp
    
    async def get_employee(self, session: AsyncSession, empid: int):
        statement = select(Employee).where(Employee.id == empid)
        result = await session.execute(statement)
        emp = result.scalar_one_or_none()

        return emp if emp else None
    
    async def create(self, session: AsyncSession, emp_create):
        new_emp = Employee(**emp_create.dict())
        session.add(new_emp)
        await session.commit()
        await session.refresh(new_emp)

        return new_emp
    
    async def delete(self, session: AsyncSession, empid: int):
        emp = await self.get_employee(session, empid)
        if emp is not None:
            await session.delete(emp)
            await session.commit()
        else:
            return None
        return emp