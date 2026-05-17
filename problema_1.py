# ============================================================
#  Universidad Nacional Abierta y a Distancia - UNAD
#  Fundamentos de Programación - Código: 213022
#  Fase 5 - Evaluación Final POA
#  Problema 1: Nivel de Compromiso de Sesiones de Clientes
#  Autor: Jesús Darío Castaño Perlaza
#  Grupo: 213022_981
# ============================================================

# --- DATOS INICIALES ---
# Formato de cada fila: [ID Cliente, Duración (segundos), Eventos Clics]
sesiones = [
    ["C001", 210, 12],
    ["C002",  45,  2],
    ["C003", 150,  7],
    ["C004", 200,  3],
    ["C005",  90, 10],
    ["C006", 300, 15],
    ["C007",  30,  1],
]


# --- MÓDULO (FUNCIÓN) ---
def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión.

    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics    (int): Número de eventos clic registrados.

    Retorna:
        str: "Alto", "Bajo" o "Medio"
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# --- GENERACIÓN DEL INFORME ---
print("=" * 45)
print("   INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
print("=" * 45)
print(f"{'ID Cliente':<12} {'Duracion(s)':<13} {'Clics':<7} {'Nivel'}")
print("-" * 45)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion   = sesion[1]
    clics      = sesion[2]

    nivel = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente:<12} {duracion:<13} {clics:<7} {nivel}")

print("=" * 45)