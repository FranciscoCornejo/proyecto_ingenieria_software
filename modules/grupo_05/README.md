# Grupo 05 · Conversión de tallas
Rama: `grupo_05`. Carpeta: `modules/grupo_05/`. PR hacia `integracion`.
Representante: Bastián Villar. Usuario: bastianvillar-beep.
Prueba de publicación del Hito 3: 12 de noviembre de 2026.

## Uso
Abrir `/modulos/grupo_05/`. Elegir género y prenda. Poleras: pecho; pantalones: cintura y cadera, en centímetros. No guarda datos.
Hombre, poleras y pecho 90 devuelve S. Se rechazan texto, vacío, medidas no finitas, cero, negativos y medidas fuera de tabla. En pantalones ambas medidas deben corresponder a la misma talla.
Se conservan los límites superiores originales y se admiten intervalos continuos: hombre/poleras 95 es S, 95.5 es M. Tabla orientativa del grupo, no un estándar universal.
Desde la raíz ejecutar `python -m pytest`.

## Intervención docente · 3 de diciembre de 2026
Entrega original: 859ff5d13e63ca1df9e3d280e5b6243430830fc1, PR #3.
El grupo aportó la tabla, programa de terminal y sus pruebas. La intervención docente resolvió el conflicto del README, separó el cálculo, conectó formulario y Flask, agregó validaciones, intervalos decimales continuos y pruebas web. Distinguir esta intervención del trabajo autónomo al evaluar.
