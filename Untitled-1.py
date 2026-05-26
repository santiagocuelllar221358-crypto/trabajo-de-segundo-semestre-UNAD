# ==========================================
# 1. MATRIZ DE INVENTARIO (Mínimo 5 artículos)
# Estructura: [Código, Nombre, Stock Actual, Stock Mínimo]
# ==========================================
inventario = [
    ["ART01", "Cuadernos", 15, 20],  # Falta stock (Pide 5)
    ["ART02", "Bolígrafos", 50, 30], # Stock suficiente (Pide 0)
    ["ART03", "Lápices", 8, 25],     # Falta stock (Pide 17)
    ["ART04", "Borradores", 40, 40], # Stock exacto (Pide 0)
    ["ART05", "Reglas", 5, 12]       # Falta stock (Pide 7)
]

# ==========================================
# 2. MÓDULO / FUNCIÓN
# Determina la cantidad exacta a pedir
# ==========================================
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Aplica la lógica de negocio:
    - Si stock_actual < stock_minimo -> Pide la diferencia.
    - Si stock_actual >= stock_minimo -> Pide cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# ==========================================
# 3. PROCESAMIENTO Y SALIDA
# Recorre la matriz e imprime el reporte final
# ==========================================
print("=== REPORTE DE AUDITORÍA DE INVENTARIO ===")
print(f"{'Artículo':<15} | {'Cantidad a Pedir':<18}")
print("-" * 38)

for articulo in inventario:
    # Extraemos los datos de cada fila usando sus posiciones (índices)
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    # Llamamos a la función para calcular la cantidad
    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    
    # Imprimimos la salida formateada para que se vea como una lista ordenada
    print(f"{nombre:<15} | {cantidad_pedir:<18}")

print("-" * 38)