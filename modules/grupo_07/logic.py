"""Lógica del módulo Grupo 07: presupuesto de actividad.

Recibe ingresos y costos estimados (en pesos), calcula el saldo
(ingresos - costos) y entrega su interpretación contable.
No guarda información entre consultas.
"""
from math import isfinite

MENSAJE_ERROR = "Error: Debe ingresar montos numéricos válidos, mayores o iguales a cero."
MONTO_MAXIMO = 1_000_000_000_000  # un billón de pesos, evita valores absurdos


def _leer_monto(valor):
    """Convierte el texto del formulario a número y valida que sea un monto permitido."""
    try:
        numero = float(str(valor).strip())
    except (ValueError, TypeError):
        raise ValueError(MENSAJE_ERROR) from None
    if not isfinite(numero) or not 0 <= numero <= MONTO_MAXIMO:
        raise ValueError(MENSAJE_ERROR)
    return numero


def calcular_presupuesto(ingresos, costos):
    """Devuelve un diccionario con el saldo y la situación contable.

    - saldo > 0  -> Ganancia (superávit)
    - saldo == 0 -> Equilibrio (sin ganancias ni pérdidas)
    - saldo < 0  -> Pérdida (déficit)
    Lanza ValueError si algún monto es vacío, texto, negativo o no finito.
    """
    ingreso = _leer_monto(ingresos)
    costo = _leer_monto(costos)
    saldo = round(ingreso - costo, 2)

    if saldo > 0:
        situacion = "Ganancia (superávit)"
    elif saldo == 0:
        situacion = "Equilibrio (sin ganancias ni pérdidas)"
    else:
        situacion = "Pérdida (déficit)"

    return {"saldo": saldo, "situacion": situacion}


def formatear_pesos(monto):
    """Formatea un monto al estilo chileno: 60000 -> $60.000 ; -40000 -> -$40.000."""
    signo = "-" if monto < 0 else ""
    entero = f"{abs(round(monto)):,}".replace(",", ".")
    return f"{signo}${entero}"
