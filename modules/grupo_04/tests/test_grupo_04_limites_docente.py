import pytest
from modules.grupo_04.logic import calcular_cupos_disponibles


@pytest.mark.parametrize("capacidad,ocupados,disponibles", [(0, 0, 0), (100, 0, 100), (100, 100, 0)])
def test_limites_permitidos(capacidad, ocupados, disponibles):
    assert calcular_cupos_disponibles(capacidad, ocupados) == disponibles


@pytest.mark.parametrize("capacidad", [101, 1000])
def test_rechaza_capacidad_superior(capacidad):
    with pytest.raises(ValueError, match="entre 0 y 100"):
        calcular_cupos_disponibles(capacidad, 0)


@pytest.mark.parametrize("capacidad,estado,texto", [(0, 200, "Cupos disponibles: 0"), (100, 200, "Cupos disponibles: 100"), (101, 400, "entre 0 y 100")])
def test_limite_servidor(client, capacidad, estado, texto):
    response = client.get("/modulos/grupo_04/calcular-cupos", query_string={"capacidad_total": capacidad, "cupos_ocupados": 0})
    assert response.status_code == estado
    assert texto in response.get_data(as_text=True)
