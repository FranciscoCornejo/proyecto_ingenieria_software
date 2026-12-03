# Grupo 06 · Presupuesto de actividad
Rama: `grupo_06`. Carpeta exclusiva: `modules/grupo_06/`. PR hacia `integracion`.

## Funcionalidad y usuario
Ayuda a quien organiza una actividad (estudiante, organizador o administrador) a saber,
antes de realizarla, si los ingresos estimados alcanzan para cubrir los costos estimados.
Calcula el saldo (`ingresos - costos`) y lo interpreta como **superávit**, **equilibrio**
o **déficit**. No guarda datos: cada consulta se calcula de nuevo.

## Cómo acceder
1. Ejecutar el proyecto desde la raíz: `python run.py` (o `.\.venv\Scripts\python.exe run.py`).
2. Abrir `http://127.0.0.1:5000/` y elegir **Grupo 06 · Presupuesto de actividad**,
   o ir directo a `http://127.0.0.1:5000/modulos/grupo_06/`.

## Entradas y límites
| Campo | Parámetro GET | Regla |
|-------|---------------|-------|
| Ingresos estimados | `ingresos` | Número entre 0 y 1.000.000.000, punto como separador decimal |
| Costos estimados | `costos` | Número entre 0 y 1.000.000.000, punto como separador decimal |

- Se usa `Decimal` para evitar errores de redondeo y se redondea a dos decimales.
- La validación se hace en Python (`logic.py`), aunque el formulario también tenga `required`, `min` y `max`.

## Ejemplo de uso
`/modulos/grupo_06/?ingresos=1000&costos=700` muestra:
Ingresos 1000.00, Costos 700.00, **Saldo: 300.00 · Estado: superavit** y el mensaje
"Superávit: los ingresos cubren los costos y sobran 300.00."

| Caso | Entrada | Resultado esperado |
|------|---------|--------------------|
| Válido | `ingresos=1000`, `costos=700` | Saldo 300.00, estado superavit (HTTP 200) |
| Límite | `ingresos=500`, `costos=500` | Saldo 0.00, estado equilibrio (HTTP 200) |
| Inválido | `ingresos=-100`, `costos=200` | HTTP 400: "El monto de ingresos debe estar entre 0 y 1.000.000.000." |

## Casos inválidos y mensajes
- Campo vacío o ausente: "Ingresa el monto de ingresos." / "Ingresa el monto de costos."
- Texto o coma decimal (`abc`, `1,5`): "El monto de ... debe ser un número válido (usa punto para decimales)."
- `nan`, `inf`: "El monto de ... debe ser un número finito."
- Negativos o mayores a 1.000.000.000: "El monto de ... debe estar entre 0 y 1.000.000.000."

En todos los casos la página responde con código HTTP 400 y muestra el mensaje en rojo.

## Archivos
- `logic.py`: `leer_monto(valor, nombre)` valida y convierte cada monto; `calcular(ingresos, costos)`
  devuelve un diccionario con `ingresos`, `costos`, `saldo`, `estado` y `mensaje`.
- `__init__.py`: Blueprint `grupo_06`, `TITLE` y ruta `index` (GET `/`) que lee el formulario
  con `request.args`, llama a `calcular` y entrega el resultado o el error a la plantilla.
- `templates/grupo_06/index.html`: formulario GET y bloque de resultado o error.
- `tests/test_grupo_06.py`: pruebas de la función y de la página (válido, límite e inválido).

## Pruebas
Desde la raíz del proyecto:
```bash
python -m pytest modules/grupo_06 -v   # solo las pruebas del grupo
python -m pytest                       # toda la suite del proyecto
```
Las pruebas cubren los tres casos del Hito 2, los extremos 0 y 1.000.000.000, redondeo con
`Decimal`, déficit, entradas inválidas (texto, vacío, negativos, `nan`, `inf`, fuera de rango),
la respuesta HTTP 400 y que no se guardan resultados entre consultas.

## Responsabilidades
- Camila Pastene (cpuniversity): implementación de `logic.py` e `__init__.py`, pruebas, Git/PR.
- Scherezade Huancapaza: coordinación, estructura base del módulo y respaldo de desarrollo y Git/PR.
- Jared Estrada: documentación (README), evidencias y respaldo de pruebas.

## Prueba de publicación
Grupo: 06
Representante: Camila Pastene
Usuario GitHub: cpuniversity
Fecha: 07/11/2026
Prueba de publicación en la rama integracion.
