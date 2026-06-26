from sqlmodel import SQLModel, Field
from datetime import date
from typing import Optional

class Employee(SQLModel, table=True):
    __tablename__ = "employees"

    id: Optional[int] = Field(default=None, primary_key=True)

    emp_code: str = Field(index=True, unique=True)
    first_name: str
    last_name: str
    email: str = Field(index=True, unique=True)
    phone: Optional[str] = None
    experience: Optional[int] = None
    joining_date: Optional[date] = None
    status: Optional[str] = None

    team_id: Optional[int] = Field(default=None, foreign_key="teams.id")
    role_id: Optional[int] = Field(default=None, foreign_key="roles.id")
    location_id: Optional[int] = Field(default=None, foreign_key="locations.id")