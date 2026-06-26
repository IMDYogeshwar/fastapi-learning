from datetime import datetime

from sqlmodel import desc, select
from sqlmodel.ext.asyncio.session import AsyncSession

from ..models.model import Employee

class Emp:

    async def get_all(self, session: AsyncSession):
        statement = select(Employee).order_by(desc(Employee.id))
        result = await session.exec(statement)

        return result.all()
