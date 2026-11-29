from flask import Blueprint, render_template, request
from .logic import calcular

TITLE = "Grupo 06 · Presupuesto de actividad"
bp = Blueprint("grupo_06", __name__, template_folder="templates")

@bp.get("/")
def index():
    ingresos = request.args.get("ingresos", "")
    costos = request.args.get("costos", "")
    resultado, error = None, None
    if "ingresos" in request.args or "costos" in request.args:
        try:
            resultado = calcular(ingresos, costos)
        except ValueError as exception:
            error = str(exception)
    return render_template(
        "grupo_06/index.html",
        ingresos=ingresos,
        costos=costos,
        resultado=resultado,
        error=error,
    ), (400 if error else 200)
