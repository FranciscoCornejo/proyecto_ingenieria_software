from decimal import Decimal

import pytest
from modules.grupo_06.logic import calcular


def test_grupo_06_page(client):
    assert client.get("/modulos/grupo_06/").status_code == 200


# Caso válido: ingresos=1000, costos=700 -> saldo 300.00, superávit.
def test_caso_valido_superavit():
    resultado = calcular("1000", "700")
    assert resultado["saldo"] == Decimal("300.00")
    assert str(resultado["saldo"]) == "300.00"
    assert resultado["estado"] == "superavit"


# Caso límite: ingresos=500, costos=500 -> saldo 0.00, equilibrio.
def test_caso_limite_equilibrio():
    resultado = calcular("500", "500")
    assert str(resultado["saldo"]) == "0.00"
    assert resultado["estado"] == "equilibrio"


def test_deficit():
    resultado = calcular("200", "350.50")
    assert str(resultado["saldo"]) == "-150.50"
    assert resultado["estado"] == "deficit"
    assert "faltan 150.50" in resultado["mensaje"]


@pytest.mark.parametrize("ingresos,costos,saldo,estado", [
    ("0", "0", "0.00", "equilibrio"),
    ("1000000000", "0", "1000000000.00", "superavit"),
    ("0", "1000000000", "-1000000000.00", "deficit"),
    ("-0", "0", "0.00", "equilibrio"),
])
def test_limites_del_rango(ingresos, costos, saldo, estado):
    resultado = calcular(ingresos, costos)
    assert str(resultado["saldo"]) == saldo
    assert resultado["estado"] == estado


def test_decimal_evita_errores_de_redondeo():
    # Con float, 0.3 - 0.1 da 0.19999999999999998; con Decimal da 0.20 exacto.
    resultado = calcular("0.3", "0.1")
    assert str(resultado["saldo"]) == "0.20"


def test_redondeo_a_dos_decimales():
    resultado = calcular("10.005", "0.004")
    assert str(resultado["ingresos"]) == "10.01"
    assert str(resultado["costos"]) == "0.00"
    assert str(resultado["saldo"]) == "10.01"


# Caso inválido: ingresos=-100, costos=200 -> ValueError (HTTP 400 en página).
@pytest.mark.parametrize("ingresos,costos", [
    ("-100", "200"),
    ("100", "-0.01"),
    ("", "200"),
    ("100", ""),
    ("   ", "200"),
    ("abc", "200"),
    ("100", "1,5"),
    ("nan", "200"),
    ("100", "inf"),
    ("-inf", "100"),
    ("1000000000.01", "0"),
    ("0", "2000000000"),
    (None, "200"),
])
def test_casos_invalidos(ingresos, costos):
    with pytest.raises(ValueError):
        calcular(ingresos, costos)


def test_mensaje_de_valor_negativo():
    with pytest.raises(ValueError, match="entre 0 y 1.000.000.000"):
        calcular("-100", "200")


def test_pagina_caso_valido(client):
    response = client.get("/modulos/grupo_06/?ingresos=1000&costos=700")
    assert response.status_code == 200
    texto = response.get_data(as_text=True)
    assert "Saldo: 300.00" in texto
    assert "superavit" in texto
    assert "Superávit" in texto


def test_pagina_caso_limite(client):
    response = client.get("/modulos/grupo_06/?ingresos=500&costos=500")
    assert response.status_code == 200
    texto = response.get_data(as_text=True)
    assert "Saldo: 0.00" in texto
    assert "equilibrio" in texto


def test_pagina_caso_invalido(client):
    response = client.get("/modulos/grupo_06/?ingresos=-100&costos=200")
    assert response.status_code == 400
    texto = response.get_data(as_text=True)
    assert "entre 0 y 1.000.000.000" in texto
    assert "Saldo:" not in texto


def test_pagina_falta_un_campo(client):
    response = client.get("/modulos/grupo_06/?ingresos=100")
    assert response.status_code == 400
    assert "Ingresa el monto de costos" in response.get_data(as_text=True)


def test_no_guarda_resultados_entre_consultas(client):
    client.get("/modulos/grupo_06/?ingresos=1000&costos=700")
    response = client.get("/modulos/grupo_06/")
    assert response.status_code == 200
    assert "Saldo:" not in response.get_data(as_text=True)
