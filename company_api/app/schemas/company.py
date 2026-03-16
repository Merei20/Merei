from pydantic import BaseModel
from typing import List


class EmployeeResponse(BaseModel):
    id: int
    full_name: str
    position: str

    class Config:
        from_attributes = True


class CompanyResponse(BaseModel):
    id: int
    name: str
    industry: str
    founded_year: int
    employees: List[EmployeeResponse] = []

    class Config:
        from_attributes = True