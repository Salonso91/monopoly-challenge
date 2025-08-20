import pytest
from fastapi.testclient import TestClient
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import app

from app.core.simulator import run_simulation

client = TestClient(app)

def test_run_simulation_structure():
    result = run_simulation()
    assert isinstance(result, dict)
    assert "vencedor" in result
    assert "jogadores" in result
    assert isinstance(result["vencedor"], str)
    assert isinstance(result["jogadores"], list)
    assert set(result["jogadores"]) == {"Impulsivo", "Exigente", "Cauteloso", "Aleatório"}

def test_simular_endpoint():
    response = client.get("/simular")
    assert response.status_code == 200
    data = response.json()
    assert "vencedor" in data
    assert "jogadores" in data
    assert isinstance(data["vencedor"], str)
    assert isinstance(data["jogadores"], list)
    assert set(data["jogadores"]) == {"Impulsivo", "Exigente", "Cauteloso", "Aleatório"}