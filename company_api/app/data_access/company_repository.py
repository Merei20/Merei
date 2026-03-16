from sqlalchemy.orm import Session, joinedload
from app.models.company import Company


def get_all_companies(db: Session):
    return db.query(Company).options(joinedload(Company.employees)).all()


def get_company_by_id(db: Session, company_id: int):
    return (
        db.query(Company)
        .options(joinedload(Company.employees))
        .filter(Company.id == company_id)
        .first()
    )   