import pytest
from modules.grupo_08.logic import GestorHogar, RepositorioInventario


def test_grupo_08_page(client):
    respuesta = client.get("/modulos/grupo_08/")
    assert respuesta.status_code == 200


def test_agregar_y_persistir_producto(tmp_path):
    repo = RepositorioInventario(tmp_path / "inv.json")
    gestor = GestorHogar(repo)
    creado = gestor.agregar_producto(
        nombre="Detergente",
        categoria="Aseo",
        descripcion="Bidon 3L",
        precio=4000,
        stock=2,
        stock_minimo=1,
    )
    assert creado["nombre"] == "Detergente"

    nuevo_gestor = GestorHogar(repo)
    estado = nuevo_gestor.obtener_estado()
    nombres = [p["nombre"] for p in estado["productos"]]
    assert "Detergente" in nombres
    assert estado["historial"][0]["tipo"] == "Entrada"
    assert estado["historial"][0]["costo"] == 8000.0


def test_sumar_y_restar_stock_con_historial(tmp_path):
    repo = RepositorioInventario(tmp_path / "inv.json")
    gestor = GestorHogar(repo)
    prod = gestor.agregar_producto("Arroz", "Alimentos", "1kg", 1500, 2, 2)

    gestor.registrar_movimiento(prod["id"], "entrada", 1)
    actualizado = gestor.registrar_movimiento(prod["id"], "salida", 2)

    assert actualizado["stock"] == 1
    estado = gestor.obtener_estado()
    assert estado["historial"][0]["tipo"] == "Salida"
    assert estado["historial"][1]["tipo"] == "Entrada"


def test_editar_y_eliminar_producto(tmp_path):
    repo = RepositorioInventario(tmp_path / "inv.json")
    gestor = GestorHogar(repo)
    prod = gestor.agregar_producto("Jabon", "Higiene", "Liquido", 2000, 3, 1)

    editado = gestor.editar_producto(
        prod["id"], "Jabon Neutro", "Higiene", "500ml", 2500, 2
    )
    assert editado["nombre"] == "Jabon Neutro"
    assert editado["precio"] == 2500.0

    gestor.eliminar_producto(prod["id"])
    estado = gestor.obtener_estado()
    ids = [p["id"] for p in estado["productos"]]
    assert prod["id"] not in ids


def test_errores_validacion_y_stock_insuficiente(tmp_path):
    repo = RepositorioInventario(tmp_path / "inv.json")
    gestor = GestorHogar(repo)

    with pytest.raises(ValueError, match="el precio debe ser mayor a cero"):
        gestor.agregar_producto("Cloro", "Aseo", "", 0, 1, 1)

    prod = gestor.agregar_producto("Shampoo", "Higiene", "", 3000, 1, 1)
    with pytest.raises(
        ValueError, match="No hay stock suficiente para realizar el consumo"
    ):
        gestor.registrar_movimiento(prod["id"], "salida", 2)
