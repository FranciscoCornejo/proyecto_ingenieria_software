"""Presupuesto de actividad: saldo entre ingresos y costos estimados."""
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

LIMITE = Decimal("1000000000")
DOS_DECIMALES = Decimal("0.01")


def leer_monto(valor, nombre):
    """Convierte el texto del formulario en un Decimal con dos decimales."""
    texto = "" if valor is None else str(valor).strip()
    if not texto:
        raise ValueError(f"Ingresa el monto de {nombre}.")
    try:
        monto = Decimal(texto)
    except InvalidOperation:
        raise ValueError(
            f"El monto de {nombre} debe ser un número válido "
            "(usa punto para decimales)."
        ) from None
    if not monto.is_finite():
        raise ValueError(f"El monto de {nombre} debe ser un número finito.")
    if monto < 0 or monto > LIMITE:
        raise ValueError(
            f"El monto de {nombre} debe estar entre 0 y 1.000.000.000."
        )
    # abs() evita mostrar "-0.00" si se ingresa "-0" (aquí el monto es >= 0).
    return abs(monto).quantize(DOS_DECIMALES, rounding=ROUND_HALF_UP)


def calcular(ingresos, costos):
    """Recibe ingresos y costos como texto; devuelve saldo e interpretación."""
    monto_ingresos = leer_monto(ingresos, "ingresos")
    monto_costos = leer_monto(costos, "costos")
    saldo = monto_ingresos - monto_costos

    if saldo > 0:
        estado = "superavit"
        mensaje = (
            f"Superávit: los ingresos cubren los costos y sobran {saldo}."
        )
    elif saldo == 0:
        estado = "equilibrio"
        mensaje = "Equilibrio: los ingresos cubren exactamente los costos."
    else:
        estado = "deficit"
        mensaje = f"Déficit: faltan {-saldo} para cubrir los costos."

    return {
        "ingresos": monto_ingresos,
        "costos": monto_costos,
        "saldo": saldo,
        "estado": estado,
        "mensaje": mensaje,
    }
