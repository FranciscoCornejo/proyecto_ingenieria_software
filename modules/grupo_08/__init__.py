from flask import Blueprint, redirect, render_template, request, url_for
from .logic import CATEGORIAS_VALIDAS, GestorHogar

TITLE = "Mi Hogar"

bp = Blueprint(
    "grupo_08",
    __name__,
    template_folder="templates",
)


@bp.route("/", methods=["GET"])
def index():
    gestor = GestorHogar()
    estado = gestor.obtener_estado()
    error = request.args.get("error")
    editar_id = request.args.get("editar", type=int)
    producto_editar = None

    if editar_id is not None:
        for prod in estado["productos"]:
            if prod["id"] == editar_id:
                producto_editar = prod
                break

    return render_template(
        "grupo_08/index.html",
        categorias=CATEGORIAS_VALIDAS,
        estado=estado,
        error=error,
        producto_editar=producto_editar,
    )


@bp.route("/agregar", methods=["GET"])
def agregar():
    gestor = GestorHogar()
    try:
        gestor.agregar_producto(
            nombre=request.args.get("nombre", ""),
            categoria=request.args.get("categoria", ""),
            descripcion=request.args.get("descripcion", ""),
            precio=request.args.get("precio", ""),
            stock=request.args.get("stock", "0"),
            stock_minimo=request.args.get("stock_minimo", "1"),
        )
    except ValueError as exc:
        return redirect(url_for("grupo_08.index", error=str(exc)))
    return redirect(url_for("grupo_08.index"))


@bp.route("/editar/<int:producto_id>", methods=["GET"])
def editar(producto_id):
    gestor = GestorHogar()
    try:
        gestor.editar_producto(
            producto_id=producto_id,
            nombre=request.args.get("nombre", ""),
            categoria=request.args.get("categoria", ""),
            descripcion=request.args.get("descripcion", ""),
            precio=request.args.get("precio", ""),
            stock_minimo=request.args.get("stock_minimo", "1"),
        )
    except ValueError as exc:
        return redirect(
            url_for("grupo_08.index", error=str(exc), editar=producto_id)
        )
    return redirect(url_for("grupo_08.index"))


@bp.route("/eliminar/<int:producto_id>", methods=["GET"])
def eliminar(producto_id):
    gestor = GestorHogar()
    try:
        gestor.eliminar_producto(producto_id)
    except ValueError as exc:
        return redirect(url_for("grupo_08.index", error=str(exc)))
    return redirect(url_for("grupo_08.index"))


@bp.route("/movimiento/<int:producto_id>/<tipo>", methods=["GET"])
def movimiento(producto_id, tipo):
    gestor = GestorHogar()
    try:
        gestor.registrar_movimiento(producto_id, tipo, 1)
    except ValueError as exc:
        return redirect(url_for("grupo_08.index", error=str(exc)))
    return redirect(url_for("grupo_08.index"))


@bp.route("/limpiar-historial", methods=["GET"])
def limpiar_historial():
    gestor = GestorHogar()
    gestor.limpiar_historial()
    return redirect(url_for("grupo_08.index"))
