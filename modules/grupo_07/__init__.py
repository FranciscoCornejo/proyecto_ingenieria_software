from flask import Blueprint, render_template, request
from .logic import calcular_presupuesto, formatear_pesos

TITLE = "Grupo 07 · Presupuesto de actividad"
bp = Blueprint("grupo_07", __name__, template_folder="templates")


@bp.get("/")
def index():
    ingresos = request.args.get("ingresos", "")
    costos = request.args.get("costos", "")
    resultado, error = None, None

    # Solo calculamos cuando el formulario fue enviado
    if "ingresos" in request.args or "costos" in request.args:
        try:
            datos = calcular_presupuesto(ingresos, costos)
            resultado = {
                "saldo": formatear_pesos(datos["saldo"]),
                "situacion": datos["situacion"],
            }
        except ValueError as exception:
            error = str(exception)

    return render_template(
        "grupo_07/index.html",
        ingresos=ingresos,
        costos=costos,
        resultado=resultado,
        error=error,
    ), (400 if error else 200)
