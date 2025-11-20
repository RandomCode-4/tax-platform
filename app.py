from fastapi import FastAPI
from api.project_routes import router as project_router
from api.expense_routes import router as expense_router
from api.tax_routes import router as tax_router

app = FastAPI(title="Tax Platform API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Tax Platform API! Visit /docs for API documentation."}

# Routers
app.include_router(project_router, prefix="/projects")
app.include_router(expense_router, prefix="/expenses")
app.include_router(tax_router, prefix="/tax")
