from fastapi import APIRouter
from models.project import Project, Material, Labor

router = APIRouter()

@router.post("/calculate")
def calculate_project(data: dict):
    materials = [Material(**m) for m in data["materials"]]
    labor = [Labor(**l) for l in data["labor"]]

    project = Project(
        name=data["name"],
        materials=materials,
        labor=labor,
        overhead_pct=data.get("overhead_pct", 0.15)
    )

    return {
        "material_cost": project.material_cost(),
        "labor_cost": project.labor_cost(),
        "overhead": project.overhead_cost(),
        "net_cost": project.net_cost(),
        "suggested_price": project.gross_price()
    }
