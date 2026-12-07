# ==================================================
# FASE 5 - FUNDAMENTOS DE PROGRAMACIÓN
# Estudiante: Cristhian Llorel Rosero López
# Fecha: Diciembre de 2026
# Descripción: Herramienta para evaluar el nivel de
# compromiso de clientes en una plataforma digital
# ==================================================

# ==================================================
# 1. CREACIÓN DE LA MATRIZ DE DATOS
# Formato por fila: [ID Cliente, Duración (segundos), Número de clics]
# ==================================================
matriz_sesiones = [
    [101, 200, 10],
    [102, 45, 2],
    [103, 150, 5],
    [104, 190, 7],
    [105, 300, 15],
    [106, 55, 4]
]

# ==================================================
# 2. FUNCIÓN PARA CLASIFICAR COMPROMISO
# Recibe: duracion en segundos y cantidad de clics
# Retorna: clasificación como cadena de texto
# ==================================================
def clasificar_nivel_compromiso(duracion_sesion, cantidad_clics):
    """
    Función que determina el nivel de compromiso de una sesión.
    
    Parámetros:
        duracion_sesion (int): Tiempo en segundos que duró la sesión
        cantidad_clics (int): Número de clics realizados por el cliente
    
    Retorno:
        str: "Alto", "Bajo" o "Medio" según las reglas establecidas
    """
    if duracion_sesion > 180 and cantidad_clics > 8:
        return "Alto"
    elif duracion_sesion < 60 or cantidad_clics < 3:
        return "Bajo"
    else:
        return "Medio"

# ==================================================
# 3. GENERACIÓN DEL INFORME FINAL
# ==================================================
print("=" * 60)
print("          INFORME DE NIVEL DE COMPROMISO")
print("        Plataforma Digital de Clientes")
print("=" * 60)
print("{:<15} | {:<12} | {:<6} | {:<15}".format("ID Cliente", "Duración (s)", "Clics", "Clasificación"))
print("-" * 60)

# Recorremos cada fila de la matriz
for registro in matriz_sesiones:
    id_cliente = registro[0]
    duracion = registro[1]
    clics = registro[2]
    
    # Llamamos a la función de clasificación
    nivel = clasificar_nivel_compromiso(duracion, clics)
    
    # Mostramos los resultados en pantalla
    print("{:<15} | {:<12} | {:<6} | {:<15}".format(id_cliente, duracion, clics, nivel))

print("-" * 60)
print("Total de sesiones evaluadas: {}".format(len(matriz_sesiones)))
print("Proceso finalizado exitosamente.")
print("=" * 60)
