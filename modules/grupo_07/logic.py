"""Lógica del módulo Grupo 07: presupuesto de actividad.

Recibe ingresos y costos estimados (en pesos), calcula el saldo
(ingresos - costos) y entrega su interpretación contable.
Usa Decimal para calcular con los decimales exactos, sin redondear.
No guarda información entre consultas.
"""
from decimal import Decimal, InvalidOperation

MENSAJE_ERROR = "Error: Debe ingresar montos numéricos válidos, mayores o iguales a cero."
MONTO_MAXIMO = Decimal("1000000000000")  # un billón de pesos, evita valores absurdos


def _leer_monto(valor):
    """Convierte el texto del formulario a Decimal y valida que sea un monto permitido."""
    try:
        numero = Decimal(str(valor).strip())
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(MENSAJE_ERROR) from None
    if not numero.is_finite() or not 0 <= numero <= MONTO_MAXIMO:
        raise ValueError(MENSAJE_ERROR)
    return numero


def calcular_presupuesto(ingresos, costos):
    """Devuelve un diccionario con el saldo exacto y la situación contable.

    - saldo > 0  -> Ganancia (superávit)
    - saldo == 0 -> Equilibrio (sin ganancias ni pérdidas)
    - saldo < 0  -> Pérdida (déficit)
    Lanza ValueError si algún monto es vacío, texto, negativo o no finito.
    """
    ingreso = _leer_monto(ingresos)
    costo = _leer_monto(costos)
    saldo = ingreso - costo  # resta exacta: 100.40 - 100 = 0.40

    if saldo > 0:
        situacion = "Ganancia (superávit)"
    elif saldo == 0:
        situacion = "Equilibrio (sin ganancias ni pérdidas)"
    else:
        situacion = "Pérdida (déficit)"

    return {"saldo": saldo, "situacion": situacion}


def formatear_pesos(monto):
    """Formatea el saldo al estilo chileno, mostrando sus decimales sin redondear.

    60000 -> $60.000 ; 0.40 -> $0,40 ; -0.40 -> -$0,40 ; 1234.567 -> $1.234,567
    """
    monto = Decimal(str(monto))
    signo = "-" if monto < 0 else ""
    valor = abs(monto)
    if valor == valor.to_integral_value():
        texto = f"{int(valor):,}"      # sin decimales: 60,000
    else:
        texto = f"{valor:,f}"          # con sus decimales: 1,234.567
    # Cambiamos al formato chileno: punto para miles y coma para decimales
    texto = texto.replace(",", "_").replace(".", ",").replace("_", ".")
    return f"{signo}${texto}"
