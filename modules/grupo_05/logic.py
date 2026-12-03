"""Implementar aquí la función pequeña acordada con el ayudante."""
"""Implementar aquí la función pequeña acordada con el ayudante."""
def conversion_ropa():
    genero = input("Ingrese el género (hombre / mujer): ").strip().lower()
    tipo_prenda = input("Ingrese la prenda que busca (poleras / pantalones): ").strip().lower()
    talla = None

    match (genero, tipo_prenda):
        # --- TALLAS MUJER (tus medidas originales) ---
        case ("mujer", "poleras"):
            pecho = float(input("Ingrese las medidas del pecho (cm): "))

            if 81 <= pecho <= 88:
                talla = "S"
            elif 89 <= pecho <= 94:
                talla = "M"
            elif 95 <= pecho <= 101:
                talla = "L"
            elif 102 <= pecho <= 112:
                talla = "XL"
            else:
                print("Talla fuera de rango")

        case ("mujer", "pantalones"):
            cintura = float(input("Ingrese las medidas de la cintura (cm): "))
            cadera = float(input("Ingrese las medidas de las caderas (cm): "))

            if 66 <= cintura <= 70 and 89 <= cadera <= 96:
                talla = "S"
            elif 71 <= cintura <= 78 and 97 <= cadera <= 101:
                talla = "M"
            elif 79 <= cintura <= 85 and 102 <= cadera <= 108:
                talla = "L"
            elif 86 <= cintura <= 97 and 109 <= cadera <= 119:
                talla = "XL"
            else:
                print("Talla fuera de rango")

        # --- TALLAS HOMBRE ---
        case ("hombre", "poleras"):
            pecho = float(input("Ingrese las medidas del pecho (cm): "))

            if 88 <= pecho <= 95:
                talla = "S"
            elif 96 <= pecho <= 103:
                talla = "M"
            elif 104 <= pecho <= 111:
                talla = "L"
            elif 112 <= pecho <= 119:
                talla = "XL"
            else:
                print("Talla fuera de rango")

        case ("hombre", "pantalones"):
            cintura = float(input("Ingrese las medidas de la cintura (cm): "))
            cadera = float(input("Ingrese las medidas de las caderas (cm): "))

            if 76 <= cintura <= 81 and 90 <= cadera <= 95:
                talla = "S"
            elif 82 <= cintura <= 87 and 96 <= cadera <= 101:
                talla = "M"
            elif 88 <= cintura <= 93 and 102 <= cadera <= 107:
                talla = "L"
            elif 94 <= cintura <= 102 and 108 <= cadera <= 115:
                talla = "XL"
            else:
                print("Talla fuera de rango")

        case _:
            print("Género o tipo de prenda no válido.")

    if talla is not None:
        print(f"Su talla aproximada es: {talla}")

if __name__ == "__main__":
    conversion_ropa()