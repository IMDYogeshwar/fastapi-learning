from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class UpdateEMP(BaseModel):
    emp_code: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    experience: Optional[int] = None
    joining_date: Optional[date] = None
    status: Optional[str] = None
    team_id: Optional[int] = None
    role_id: Optional[int] = None
    location_id: Optional[int] = None