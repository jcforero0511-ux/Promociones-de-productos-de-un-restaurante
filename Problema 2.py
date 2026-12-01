
# Autor: Julio César Forero González
# Problema 2: Promociones de productos de un restaurante

# Matriz de productos: [Nombre, Categoria, Precio base]
menu = [
    ["Hamburguesa", "Comidas rapidas", 25000],
    ["Pizza", "Comidas rapidas", 35000],
    ["Perro caliente", "Comidas rapidas", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Jugo natural", "Bebidas", 12000],
    ["Carne asada", "Platos especiales", 45000]
]

# Condiciones de la promocion
categoria_objetivo = "Comidas rapidas"
umbral = 20000
descuento = 0.15

# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los productos y sus precios
print("==============================================")
print("       MENU DEL RESTAURANTE")
print("==============================================")
print("Autor: Julio Cesar Forero Gonzalez")
print("Categoria promocional:", categoria_objetivo)
print("Descuento aplicado: 15%")
print("Precio minimo para promocion: $", umbral)
print("----------------------------------------------")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio base: $", format(precio_base, ",.0f"))
    print("Precio final: $", format(precio_final, ",.0f"))

    if precio_final < precio_base:
        print("Promocion aplicada: SI")
    else:
        print("Promocion aplicada: NO")

    print("----------------------------------------------")

print("Fin del programa")
