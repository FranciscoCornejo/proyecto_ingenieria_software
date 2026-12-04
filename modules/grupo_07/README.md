# Grupo 07 · Presupuesto de actividad
Rama: `grupo_07`. Carpeta exclusiva: `modules/grupo_07/`. PR hacia `integracion`.

- **Funcionalidad y usuario:** calcula el saldo de una actividad o evento (ingresos − costos)
  e indica si hay ganancia, pérdida o equilibrio. Ayuda a coordinadores de proyectos,
  gestores comunitarios y administradores de actividades.
- **Cómo acceder:** ejecutar el proyecto (`.\.venv\Scripts\python.exe run.py`) y abrir
  `http://127.0.0.1:5000/modulos/grupo_07/`.
- **Entradas y límites:** `ingresos` y `costos` en pesos, números (decimales con punto)
  entre 0 y 1.000.000.000.000.
- **Resultado (ejemplo):** ingresos 150000 y costos 90000 → `Saldo: $60.000`,
  `Situación contable: Ganancia (superávit)`.
  Si el saldo es 0 → Equilibrio; si es negativo → Pérdida (déficit).
- **Casos inválidos:** campo vacío, texto, negativos, `nan` o `inf` → mensaje
  "Error: Debe ingresar montos numéricos válidos, mayores o iguales a cero." (HTTP 400).
- **Archivos:** `logic.py` valida y calcula (`calcular_presupuesto`); `__init__.py` recibe
  el formulario (GET) y llama a la función; `templates/grupo_07/index.html` muestra el resultado.
- **Pruebas:** `modules/grupo_07/tests/test_grupo_07.py` (casos válido, límite e inválido,
  lógica y pantalla). Ejecutar solo las del grupo:
  `.\.venv\Scripts\python.exe -m pytest modules/grupo_07 -v`
  o todas las del proyecto: `.\.venv\Scripts\python.exe -m pytest`.
- **Responsabilidades:** Javiera Herrera (Javi-HG): lógica, controlador y publicación en GitHub.
  Lucas Ortega (Flaackito): interfaz y pruebas.
- **Ajuste respecto del Hito 2:** el formulario usa solo GET (no POST), porque la base del
  proyecto exige que las rutas de los módulos sean GET.

No usa base de datos ni guarda información entre consultas.

## Prueba de publicación
Grupo: 07
Representante: Javiera Herrera
Usuario GitHub: Javi-HG
Fecha: 09/11/2026
Prueba de publicación en la rama integracion.
