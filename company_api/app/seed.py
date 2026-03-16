from app.core.database import SessionLocal
from app.models.company import Company
from app.models.employee import Employee


def seed_data():
    db = SessionLocal()

    if db.query(Company).first():
        print("Database already seeded")
        db.close()
        return

    company1 = Company(name="TechNova", industry="IT", founded_year=2010)
    company2 = Company(name="BuildMax", industry="Construction", founded_year=2005)

    db.add_all([company1, company2])
    db.commit()

    db.refresh(company1)
    db.refresh(company2)

    employees = [
        Employee(full_name="Ivan Petrov", position="Backend Developer", company_id=company1.id),
        Employee(full_name="Anna Sidorova", position="QA Engineer", company_id=company1.id),
        Employee(full_name="Sergey Ivanov", position="Project Manager", company_id=company2.id),
    ]

    db.add_all(employees)
    db.commit()
    db.close()

    print("Seed completed")


if __name__ == "__main__":
    seed_data()