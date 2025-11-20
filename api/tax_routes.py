from fastapi import APIRouter
from engines.tax_engine import tax_einzelunternehmen, tax_gmbh

router = APIRouter()

@router.post("/einzel")
def tax_eu(data: dict):
    return tax_einzelunternehmen(data["revenue"], data["expenses"])

@router.post("/gmbh")
def tax_gmbh_route(data: dict):
    return tax_gmbh(
        data["revenue"],
        data["expenses"],
        data["salaries"],
        data.get("hebesatz", 0.45)
    )
