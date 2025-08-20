from fastapi import APIRouter
from app.core.simulator import run_simulation

router = APIRouter()

@router.get("/simular")
def simular_jogo():
    resultado = run_simulation()
    return resultado