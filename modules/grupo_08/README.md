# Grupo 08
Rama: `grupo_08`. Carpeta exclusiva: `modules/grupo_08/`. PR hacia `integracion`.

Completar:
- Funcionalidad acordada y usuario al que ayuda: Nosotros desarrollamos una calculadora web de inventario y gastos domésticos ("Mi Hogar") que ayuda a la persona encargada de las compras de una casa a registrar ingresos o consumos de productos, recibir alertas cuando queda poco stock y conocer el gasto total junto con sus promedios semanal, quincenal y mensual por categoría, sin guardar datos en una base de datos.

- Entradas y límites permitidos: Recibimos 7 datos en el formulario: nombre del producto (texto obligatorio, no vacío), categoría (Alimentos, Higiene, Limpieza u Otros), precio unitario (mayor a 0), stock actual (entero mayor o igual a 0), movimiento de stock (entero positivo para compra o negativo para consumo, sin que el stock final baje de 0), stock mínimo para alerta (entero mayor o igual a 0) y gasto mensual previo de la categoría (mayor o igual a 0).

- Resultado esperado (un ejemplo concreto): Si ingresamos "Detergente" en categoría "Limpieza", precio 4000, stock actual 3, movimiento +2 (compra), stock mínimo 2 y gasto previo 12000, el módulo entrega stock final de 5 unidades (sin alerta de bajo stock), valor de inventario $20000.0, costo de compra $8000.0, total mensual en Limpieza $20000.0, promedio semanal $5000.0, quincenal $10000.0 y mensual $20000.0.

- Casos inválidos y mensaje esperado: Nombre vacío ("el nombre del producto es obligatorio"), precio menor o igual a 0 ("el precio debe ser mayor a cero"), stock o gasto previo negativo ("el stock y el gasto previo no pueden ser negativos"), consumo mayor al stock disponible ("no hay stock suficiente para realizar el consumo") y texto en campos numéricos ("los valores numericos ingresados no son validos").

- Pruebas agregadas y cómo demostrar la función: Agregamos 4 pruebas unitarias en modules/grupo_08/tests/test_grupo_08.py con pytest (cálculo válido con compra y promedios, caso límite de alerta de stock mínimo, error por stock insuficiente y error por precio en cero). Se demuestra ejecutando pytest modules/grupo_08/tests/test_grupo_08.py y probando la vista web en http://127.0.0.1:5000/grupo_08.

- Responsabilidades y cambios de los integrantes: Dylan Yinier Arredondo Alvarado coordinó el equipo y redactó la documentación del README.md.; Izan Enrique Martinez Lazo programó la lógica en logic.py, la ruta Flask en __init__.py y la vista HTML en index.html; y Juan David Narvaes Hoyos implementó las pruebas en test_grupo_08.py y gestionó las ramas en GitHub y realizó las publicaciones

La pantalla inicial no es la entrega terminada. Implementar una función pequeña que reciba datos del formulario y muestre un resultado, sin guardar información.