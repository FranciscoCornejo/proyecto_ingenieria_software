from abc import ABC, abstractmethod
from datetime import datetime, timedelta
import json
from pathlib import Path

CATEGORIAS_VALIDAS = ("Alimentos", "Aseo", "Higiene", "Otros")

DATOS_INICIALES = {
    "siguiente_id": 5,
    "productos": [
        {
            "id": 1,
            "nombre": "Alfajor blanco",
            "categoria": "Alimentos",
            "descripcion": "Alfajor banado en chocolate blanco",
            "precio": 620.0,
            "stock": 14,
            "stock_minimo": 3,
        },
        {
            "id": 2,
            "nombre": "Not milk",
            "categoria": "Alimentos",
            "descripcion": "A base de almendra sabor original",
            "precio": 2590.0,
            "stock": 2,
            "stock_minimo": 2,
        },
        {
            "id": 3,
            "nombre": "Trapero desechable",
            "categoria": "Aseo",
            "descripcion": "Pack 5 traperos desechables",
            "precio": 2999.0,
            "stock": 3,
            "stock_minimo": 1,
        },
        {
            "id": 4,
            "nombre": "Noble papel",
            "categoria": "Higiene",
            "descripcion": "Doble hoja Pack de 4",
            "precio": 990.0,
            "stock": 4,
            "stock_minimo": 2,
        },
    ],
    "historial": [],
}


class EstrategiaMovimiento(ABC):

    @abstractmethod
    def aplicar(self, stock_actual, cantidad, precio):
        pass


class MovimientoEntrada(EstrategiaMovimiento):

    def aplicar(self, stock_actual, cantidad, precio):
        nuevo_stock = stock_actual + cantidad
        costo = round(precio * cantidad, 2)
        return nuevo_stock, costo, "Entrada"


class MovimientoSalida(EstrategiaMovimiento):

    def aplicar(self, stock_actual, cantidad, precio):
        if stock_actual < cantidad:
            raise ValueError(
                "No hay stock suficiente para realizar el consumo"
            )
        nuevo_stock = stock_actual - cantidad
        return nuevo_stock, 0.0, "Salida"


class RepositorioInventario:

    def __init__(self, ruta_archivo=None):
        if ruta_archivo is None:
            base = Path(__file__).parent / "data"
            base.mkdir(parents=True, exist_ok=True)
            self.ruta = base / "inventario.json"
        else:
            self.ruta = Path(ruta_archivo)
            self.ruta.parent.mkdir(parents=True, exist_ok=True)

    def cargar(self):
        if not self.ruta.exists():
            datos = json.loads(json.dumps(DATOS_INICIALES))
            self.guardar(datos)
            return datos
        with self.ruta.open("r", encoding="utf-8") as archivo:
            return json.load(archivo)

    def guardar(self, datos):
        with self.ruta.open("w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=2)


class GestorHogar:

    def __init__(self, repositorio=None):
        self.repositorio = repositorio or RepositorioInventario()

    def _validar_producto(
        self,
        nombre,
        categoria,
        descripcion,
        precio,
        stock,
        stock_minimo,
    ):
        nombre_limpio = str(nombre).strip() if nombre is not None else ""
        if not nombre_limpio:
            raise ValueError("el nombre del producto es obligatorio")

        if categoria not in CATEGORIAS_VALIDAS:
            raise ValueError("la categoria seleccionada no es valida")

        try:
            precio_val = float(precio)
            stock_val = int(stock)
            min_val = int(stock_minimo)
        except (TypeError, ValueError):
            raise ValueError(
                "los valores numericos ingresados no son validos"
            )

        if precio_val <= 0:
            raise ValueError("el precio debe ser mayor a cero")

        if stock_val < 0 or min_val < 0:
            raise ValueError("el stock no puede ser negativo")

        desc_limpia = str(descripcion).strip() if descripcion else ""
        return {
            "nombre": nombre_limpio,
            "categoria": categoria,
            "descripcion": desc_limpia,
            "precio": round(precio_val, 2),
            "stock": stock_val,
            "stock_minimo": min_val,
        }

    def agregar_producto(
        self,
        nombre,
        categoria,
        descripcion,
        precio,
        stock,
        stock_minimo,
    ):
        validado = self._validar_producto(
            nombre, categoria, descripcion, precio, stock, stock_minimo
        )
        datos = self.repositorio.cargar()
        nuevo_id = datos["siguiente_id"]
        datos["siguiente_id"] = nuevo_id + 1
        producto = {"id": nuevo_id, **validado}
        datos["productos"].append(producto)

        if validado["stock"] > 0:
            datos["historial"].insert(
                0,
                {
                    "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
                    "tipo": "Entrada",
                    "producto": validado["nombre"],
                    "categoria": validado["categoria"],
                    "cantidad": validado["stock"],
                    "costo": round(validado["precio"] * validado["stock"], 2),
                },
            )

        self.repositorio.guardar(datos)
        return producto

    def editar_producto(
        self,
        producto_id,
        nombre,
        categoria,
        descripcion,
        precio,
        stock_minimo,
    ):
        datos = self.repositorio.cargar()
        objetivo = None
        for item in datos["productos"]:
            if item["id"] == producto_id:
                objetivo = item
                break

        if objetivo is None:
            raise ValueError("producto no encontrado")

        validado = self._validar_producto(
            nombre,
            categoria,
            descripcion,
            precio,
            objetivo["stock"],
            stock_minimo,
        )
        objetivo.update(validado)
        self.repositorio.guardar(datos)
        return objetivo

    def eliminar_producto(self, producto_id):
        datos = self.repositorio.cargar()
        antes = len(datos["productos"])
        datos["productos"] = [
            p for p in datos["productos"] if p["id"] != producto_id
        ]
        if len(datos["productos"]) == antes:
            raise ValueError("producto no encontrado")
        self.repositorio.guardar(datos)

    def registrar_movimiento(self, producto_id, tipo, cantidad=1):
        try:
            cant_val = int(cantidad)
        except (TypeError, ValueError):
            raise ValueError("la cantidad debe ser un numero entero")

        if cant_val <= 0:
            raise ValueError("la cantidad debe ser mayor a cero")

        if tipo == "entrada":
            estrategia = MovimientoEntrada()
        elif tipo == "salida":
            estrategia = MovimientoSalida()
        else:
            raise ValueError("tipo de movimiento no valido")

        datos = self.repositorio.cargar()
        objetivo = None
        for item in datos["productos"]:
            if item["id"] == producto_id:
                objetivo = item
                break

        if objetivo is None:
            raise ValueError("producto no encontrado")

        nuevo_stock, costo, etiqueta = estrategia.aplicar(
            objetivo["stock"], cant_val, objetivo["precio"]
        )
        objetivo["stock"] = nuevo_stock

        datos["historial"].insert(
            0,
            {
                "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "tipo": etiqueta,
                "producto": objetivo["nombre"],
                "categoria": objetivo["categoria"],
                "cantidad": cant_val,
                "costo": costo,
            },
        )
        self.repositorio.guardar(datos)
        return objetivo

    def limpiar_historial(self):
        datos = self.repositorio.cargar()
        datos["historial"] = []
        self.repositorio.guardar(datos)

    def obtener_estado(self):
        datos = self.repositorio.cargar()
        agrupados = {cat: [] for cat in CATEGORIAS_VALIDAS}
        totales_categoria = {cat: 0.0 for cat in CATEGORIAS_VALIDAS}
        valor_total = 0.0
        alertas = 0

        for prod in datos["productos"]:
            bajo_stock = prod["stock"] <= prod["stock_minimo"]
            if bajo_stock:
                alertas += 1
            subtotal = round(prod["precio"] * prod["stock"], 2)
            valor_total += subtotal
            cat = prod["categoria"]
            if cat not in agrupados:
                agrupados[cat] = []
                totales_categoria[cat] = 0.0
            totales_categoria[cat] = round(
                totales_categoria[cat] + subtotal, 2
            )
            agrupados[cat].append(
                {**prod, "bajo_stock": bajo_stock, "subtotal": subtotal}
            )

        ahora = datetime.now()
        inicio_semana = (ahora - timedelta(days=ahora.weekday())).replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        primera_quincena = ahora.day <= 15

        gasto_mensual = 0.0
        gasto_semanal = 0.0
        gasto_quincenal = 0.0

        for mov in datos["historial"]:
            costo = float(mov.get("costo", 0.0))
            if costo <= 0:
                continue
            try:
                fecha_mov = datetime.strptime(mov["fecha"], "%d/%m/%Y %H:%M")
            except (KeyError, ValueError):
                continue

            if fecha_mov >= inicio_semana:
                gasto_semanal += costo

            if fecha_mov.year == ahora.year and fecha_mov.month == ahora.month:
                gasto_mensual += costo
                if (primera_quincena and fecha_mov.day <= 15) or (
                    not primera_quincena and fecha_mov.day > 15
                ):
                    gasto_quincenal += costo

        return {
            "agrupados": agrupados,
            "totales_categoria": totales_categoria,
            "valor_total": round(valor_total, 2),
            "gasto_mensual": round(gasto_mensual, 2),
            "promedio_semanal": round(gasto_semanal, 2),
            "promedio_quincenal": round(gasto_quincenal, 2),
            "alertas": alertas,
            "historial": datos["historial"],
            "productos": datos["productos"],
        }
