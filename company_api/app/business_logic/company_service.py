from sqlalchemy.orm import Session
from app.data_access.company_repository import get_all_companies, get_company_by_id


def fetch_all_companies(db: Session):
    return get_all_companies(db)


def fetch_company(db: Session, company_id: int):
    return get_company_by_id(db, company_id)