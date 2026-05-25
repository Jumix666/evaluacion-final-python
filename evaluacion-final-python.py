# =================================================================
# Problema 1: Evaluación del nivel de compromiso de sesiones
# Formato de matriz: [ID Cliente, Duración (segundos), Eventos Clics]
# =================================================================

# 1. Datos Iniciales: Matriz con 5 filas de datos
sesiones_clientes = [
    [101, 200, 10],  # Debería ser "Alto" (Duración > 180 y Clics > 8)
    [102, 45, 5],    # Debería ser "Bajo" (Duración < 60)
    [103, 120, 5],   # Debería ser "Medio" (No cumple ninguna de las anteriores)
    [104, 190, 2],   # Debería ser "Bajo" (Clics < 3)
    [105, 300, 15]   # Debería ser "Alto" (Duración > 180 y Clics > 8)
]

# 2. Módulo: Función para calcular la clasificación
def calcular_compromiso(duracion, clics):
    """
    Evalúa el nivel de compromiso basándose en duración y clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# 3. Salida: Generar el informe
def generar_informe(matriz_sesiones):
    print("-" * 40)
    print(f"{'ID Cliente':<15} | {'Nivel de Compromiso':<20}")
    print("-" * 40)
    
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado a la función de lógica de negocio
        clasificacion = calcular_compromiso(duracion, clics)
        
        print(f"{id_cliente:<15} | {clasificacion:<20}")
    
    print("-" * 40)

# Ejecución del programa principal
if __name__ == "__main__":
    generar_informe(sesiones_clientes)