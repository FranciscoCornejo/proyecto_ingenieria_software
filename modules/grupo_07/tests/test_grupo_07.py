import pytest
from modules.grupo_07.logic import calcular_presupuesto, formatear_pesos


def test_grupo_07_page(client):
    assert client.get("/modulos/grupo_07/").status_code == 200


# --- Caso válido: ganancia ---
def test_grupo_07_ganancia():
    resultado = calcular_presupuesto("150000", "90000")
    assert resultado["saldo"] == 60000
    assert resultado["situacion"].startswith("Ganancia")


def test_grupo_07_perdida():
    resultado = calcular_presupuesto("40000", "80000")
    assert resultado["saldo"] == -40000
    assert resultado["situacion"].startswith("Pérdida")


# --- Caso límite: equilibrio y ceros ---
@pytest.mark.parametrize("ingresos,costos", [("50000", "50000"), ("0", "0")])
def test_grupo_07_equilibrio(ingresos, costos):
    resultado = calcular_presupuesto(ingresos, costos)
    assert resultado["saldo"] == 0
    assert resultado["situacion"].startswith("Equilibrio")


# --- Caso inválido ---
@pytest.mark.parametrize("ingresos,costos", [
    ("-15000", "1000"), ("abc", "1000"), ("", "1000"),
    ("1000", "-1"), ("nan", "0"), ("inf", "0"), ("1000", ""),
])
def test_grupo_07_invalidos(ingresos, costos):
    with pytest.raises(ValueError):
        calcular_presupuesto(ingresos, costos)


def test_grupo_07_formato_pesos():
    assert formatear_pesos(60000) == "$60.000"
    assert formatear_pesos(-40000) == "-$40.000"
    assert formatear_pesos(0) == "$0"


# --- Pruebas de la pantalla ---
def test_grupo_07_pagina_valida(client):
    response = client.get("/modulos/grupo_07/?ingresos=150000&costos=90000")
    assert response.status_code == 200
    assert "$60.000".encode() in response.data
    assert "Ganancia".encode() in response.data


def test_grupo_07_pagina_limite(client):
    response = client.get("/modulos/grupo_07/?ingresos=50000&costos=50000")
    assert response.status_code == 200
    assert "Equilibrio".encode() in response.data


def test_grupo_07_pagina_invalida(client):
    response = client.get("/modulos/grupo_07/?ingresos=-15000&costos=1000")
    assert response.status_code == 400
    assert "montos numéricos válidos".encode() in response.data
