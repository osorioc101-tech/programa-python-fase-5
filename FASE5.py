#Juan Camilo Osorio Giraldo 
# Grupo:213022A_2201
#Programa Ingeniería electrónica 
#Codigo fuente: Autoría propia
#FUNDAMENTOS DE PROGRAMACIÓN

# Función para calcular cantidad a pedir
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Matriz: [Código, Nombre, Stock Mínimo]
inventario = [
    ["A001", "Cuaderno", 20],
    ["A002", "Lápiz", 30],
    ["A003", "Borrador", 15],
    ["A004", "Regla", 10],
    ["A005", "Sacapuntas", 12]
]

lista_pedidos = []

print("AUDITORÍA DE INVENTARIO")

# Ingresar stock actual de cada artículo
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_minimo = articulo[2]
    
    stock_actual = int(input(f"{nombre} - Stock actual: "))
    
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    
    if cantidad > 0:
        lista_pedidos.append([nombre, cantidad])
        print(f"  → Pedir: {cantidad} unidades")

# Mostrar resultados
print("LISTA DE PEDIDOS:")


if len(lista_pedidos) == 0:
    print("No se requieren pedidos")
else:
    for pedido in lista_pedidos:
        print(f"{pedido[0]}: {pedido[1]} unidades")
    
    print(f"\nTotal: {len(lista_pedidos)} artículos a pedir")

