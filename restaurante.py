# luis español 
# Este programa calcula el precio final de los productos en un menú de restaurante, aplicando un descuento del 15% a los productos de la categoría "Comida Rapida" que tengan un precio base superior a 20,000. El programa también maneja posibles errores durante el procesamiento de los productos.
# Ingenieria en sistemas - Unad
#curso fundamentos de programacion 
# codigo 213022A

MENU = [
    {"producto": "Hamburguesa doble", "categoria": "Comida Rapida", "precio": 45000},
    {"producto": "Hamburguesa sencilla", "categoria": "Comida Rapida", "precio": 30000},
    {"producto": "Perro caliente", "categoria": "Comida Rapida", "precio": 45000},
    {"producto": "Salchipapa", "categoria": "Comida Rapida", "precio": 35000},
    {"producto": "Jugo natural", "categoria": "Bebidas", "precio": 5000},
    {"producto": "Gaseosa Familiar", "categoria": "Bebidas", "precio": 12000}
]

#condiciones promocion
categoria_meta = "Comida Rapida"
precio_minimo = 20000
descuento = 0.15

def calcular_precio_final(producto, categoria_objetivo, umbral, descuento):
    nombre = producto["producto"]
    categoria = producto["categoria"]
    precio_base = producto["precio"]
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base
    return nombre, categoria, precio_base, precio_final

# Generar informe de precios finales 
for item in MENU:
    try:
        resultado = calcular_precio_final(item, categoria_meta, precio_minimo, descuento)
        print(f"Producto: {resultado[0]} | Categoría: {resultado[1]} | Precio Base: {resultado[2]} | Precio Final: {resultado[3]:.2f}")
    except Exception as e:
        print(f"Error procesando {item['producto']}: {e}")





