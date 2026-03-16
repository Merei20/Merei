from fastapi import FastAPI
from app.api.company_routes import router as company_router

app = FastAPI(title="Company API")

app.include_router(company_router)


@app.get("/")
def root():
    return {"message": "Company API is running"}