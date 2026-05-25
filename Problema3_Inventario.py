# Fase 5 - Evaluación Final POA
# Estudiante: Jhon Stiven Bonilla Duero
# Problema escogido: Problema 3 (Auditoria de inventario)

# Funcion para saber cuanto hay que pedir de cada articulo
def calcular_pedido(actual, minimo):
    if actual < minimo:
        falta = minimo - actual
        return falta
    else:
     
        return 0

def main():
    inventario = [
        ["A01", "Teclado inalambrico", 8, 15],
        ["A02", "Mouse optico", 20, 10],
        ["A03", "Monitor 24 pulgadas", 3, 5],
        ["A04", "Cable HDMI", 12, 12],
        ["A05", "Camara web", 2, 8]
    ]
    
    print("--- REVISIÓN DE INVENTARIO ---")
    
    # Ciclo para recorrer la matriz fila por fila
    for producto in inventario:
        codigo = producto[0]
        nombre = producto[1]
        stock_actual = producto[2]
        stock_minimo = producto[3]
        
        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
        
        if cantidad_pedir > 0:
            print(f"Del producto {nombre} toca pedir: {cantidad_pedir} unidades.")
        else:
            print(f"Del producto {nombre} el stock esta bien, pedir: 0.")


if __name__ == "__main__":
    main()