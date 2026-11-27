
# Programa de promociones para un restaurante

# Matriz con nombre, categoria y precio base de los productos
menu = [
    ["Hamburguesa artesanal", "Platos fuertes", 28000],
    ["Pizza personal", "Platos fuertes", 18000],
    ["Ensalada Cesar", "Ensaladas", 22000],
    ["Limonada natural", "Bebidas", 8000],
    ["Pasta Alfredo", "Platos fuertes", 26000],
    ["Brownie con helado", "Postres", 15000]
]

# Condiciones de la promocion
categoria_objetivo = "Platos fuertes"
umbral = 20000
descuento = 0.15

# Funcion para calcular el precio final
def calcular_precio_final(producto):
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados de los productos
print("PROMOCIONES DEL RESTAURANTE")
print("-----------------------------------------------")
print("Producto                 Precio base  Precio final")
print("-----------------------------------------------")

for producto in menu:
    precio_base = producto[2]
    precio_final = calcular_precio_final(producto)

    print(f"{producto[0]:23} ${precio_base:9,.0f}  ${precio_final:10,.0f}")

print("-----------------------------------------------")
print("Consulta de promociones finalizada.")


