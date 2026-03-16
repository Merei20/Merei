from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.business_logic.company_service import fetch_all_companies, fetch_company
from app.schemas.company import CompanyResponse

router = APIRouter(prefix="/companies", tags=["Companies"])


@router.get("/", response_model=list[CompanyResponse])
def get_companies(db: Session = Depends(get_db)):
    return fetch_all_companies(db)


@router.get("/{company_id}", response_model=CompanyResponse)
def get_company(company_id: int, db: Session = Depends(get_db)):
    company = fetch_company(db, company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company