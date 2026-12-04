# grupo_04  – Módulo de disponibilidad de cupos

**Grupo:** 04  
**Módulo:** Disponibilidad de cupos  

Este módulo permite conocer cuántos cupos quedan disponibles para un servicio, considerando su capacidad total y la cantidad de cupos que ya están ocupados. Su objetivo es evitar ofrecer más cupos de los existentes y determinar cuándo se debe cerrar la venta.

## 1. Cómo acceder al módulo

### Clonar el repositorio

Desde una terminal, ejecuta los siguientes comandos para descargar el proyecto:

```bash
git clone https://github.com/FranciscoCornejo/proyecto_ingenieria_software
cd proyecto_ingenieria_software
```

### Ubicación del módulo

El módulo correspondiente al Grupo 04 se encuentra en la siguiente carpeta:

```text
modules/grupo_04/
```

Para acceder directamente a ella, ejecuta:

```bash
cd modules/grupo_04
```

La función principal del módulo se encuentra en el archivo `logic.py` y se llama `calcular_cupos_disponibles`.

### Acceso desde la aplicación

Una vez ejecutado el proyecto, ingresa al Portal de funcionalidades y selecciona el módulo del Grupo 04 mediante la opción **Abrir módulo**.

La ruta asociada al módulo es:

```text
/modulos/grupo_04/
```

## 2. Entradas y validaciones

El módulo recibe dos datos necesarios para calcular la disponibilidad de cupos:

| Entrada | Descripción | Tipo | Valores permitidos |
|---|---|---|---|
| `capacidad_total` | Cantidad máxima de cupos del servicio. | Entero sin signo (`uint`). | Números enteros entre 0 y 100. |
| `cupos_ocupados` | Cantidad de cupos que ya están ocupados. | Entero sin signo (`uint`). | Números enteros desde 0 hasta la capacidad total. |

### Validaciones

Antes de realizar el cálculo, el módulo comprueba que:

- Ambos campos sean obligatorios y no estén vacíos.
- Los datos ingresados contengan únicamente números.
- Los valores correspondan a números enteros.
- Ninguna entrada sea menor que 0.
- La cantidad de cupos ocupados no supere la capacidad total.
- La capacidad total se encuentre entre 0 y 100, según los límites establecidos.

Si alguna condición no se cumple, el sistema muestra un mensaje de error indicando el problema.

### Resultado

El módulo entrega una salida llamada `cupos_disponibles`, que corresponde a la cantidad de cupos que todavía pueden ocuparse.

El resultado se obtiene mediante la siguiente operación:

```text
cupos_disponibles = capacidad_total - cupos_ocupados
```

Si el resultado es 0, el sistema informa que no quedan cupos disponibles.

## 3. Ejemplo de uso

Para comprender mejor el funcionamiento del módulo, podemos utilizar como ejemplo la venta de entradas para una función de cine.

Supongamos que una sala tiene una capacidad máxima de 100 personas y que ya se han vendido 30 entradas. Para conocer cuántas entradas todavía se pueden vender, ingresamos los siguientes valores:

- `capacidad_total`: **100**
- `cupos_ocupados`: **30**

El sistema valida los datos y realiza la siguiente operación:

```text
cupos_disponibles = 100 - 30
cupos_disponibles = 70
```

**Resultado obtenido:**

```text
Cupos disponibles: 70
```

Esto significa que la sala tiene espacio para 70 personas más. Por lo tanto, se pueden seguir vendiendo entradas hasta alcanzar la capacidad máxima de 100 personas.

Si posteriormente se venden las 70 entradas restantes, el resultado será 0 y el sistema indicará que ya no quedan cupos disponibles.

Este mismo funcionamiento puede aplicarse a otros servicios, como reservas de alojamientos, actividades recreativas o atención de clientes.

## 4. Cómo ejecutar el proyecto

Los siguientes pasos deben realizarse desde la carpeta raíz del repositorio, utilizando PowerShell.

**1. Crear el entorno virtual:**

```powershell
python -m venv .venv
```

**2. Activar el entorno virtual:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**3. Instalar las dependencias necesarias:**

```powershell
python -m pip install -r .\requirements.txt -r .\requirements-dev.txt
```

**4. Ejecutar la aplicación:**

```powershell
python .\run.py
```

Si la ejecución es correcta, Flask iniciará la aplicación y mostrará un mensaje indicando que está sirviendo el proyecto.

## 5. Cómo ejecutar las pruebas del Grupo 04

Para comprobar el funcionamiento del módulo, primero asegúrate de tener el entorno virtual activado.

Desde la carpeta raíz del repositorio, ingresa al directorio de pruebas:

```powershell
cd .\modules\grupo_04\tests\
```

Luego, ejecuta las pruebas utilizando Pytest:

```powershell
python -m pytest .\test_grupo_04.py
```

**Resultado esperado según las pruebas realizadas:**

```text
6 passed in 0.18s
```

Este resultado indica que las seis pruebas del módulo se ejecutaron correctamente.

## 6. Casos de comprobación del módulo

Se consideran tres casos principales para verificar el funcionamiento de la solución:

| Caso | `capacidad_total` | `cupos_ocupados` | Resultado esperado |
|---|---:|---:|---|
| Válido | 100 | 30 | 70 cupos disponibles. |
| Límite | 50 | 50 | 0 cupos disponibles y aviso de que no quedan cupos. |
| Inválido | 20 | 40 | Mensaje de error indicando que los cupos ocupados superan la capacidad total. |

Estos casos permiten comprobar que el módulo realiza correctamente el cálculo, reconoce cuando se alcanza el límite de capacidad y evita aceptar datos que incumplan las reglas establecidas.

---

**Integrantes:** Jose Reyes, Jhan Cabrera, Juan Montoya y Ricardo Chirinos.

**Repositorio:** https://github.com/FranciscoCornejo/proyecto_ingenieria_software

## Intervención docente · 3 de diciembre de 2026
Se agregó la validación de capacidad máxima 100 en el servidor, se ajustaron las pruebas aleatorias a ese límite y se incorporaron pruebas de función y ruta para 0, 100 y 101. Se corrigió la ruta documentada. La implementación funcional original del módulo corresponde al grupo; esta corrección puntual debe distinguirse al evaluar.

