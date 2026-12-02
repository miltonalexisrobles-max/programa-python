# ============================================================
# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación
# Problema 5: Horas trabajadas por un equipo durante la semana
# ============================================================

# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_trabajadas = [
    ["Ana Gómez",   8, 8, 9, 8, 8],
    ["Luis Pérez",  9, 9, 9, 9, 9],
    ["Marta Rojas", 7, 8, 6, 7, 8],
    ["Carlos Díaz", 8, 9, 8, 8, 7]
]

UMBRAL_SOBRETIEMPO = 40


def calcular_total_semanal(recurso):
    """Suma las horas de lunes a viernes de un recurso.
    recurso: lista [nombre, l1, l2, l3, l4, l5]"""
    total = 0
    for i in range(1, len(recurso)):  # posiciones 1 a 5
        total += recurso[i]
    return total


def clasificar_jornada(total):
    """Clasifica la jornada según el total de horas semanales."""
    if total > UMBRAL_SOBRETIEMPO:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_informe(matriz):
    """Recorre la matriz y muestra el informe por recurso."""
    print(f"{'Recurso':<15}{'Total horas':<15}{'Clasificación'}")
    print("-" * 45)
    for recurso in matriz:
        nombre = recurso[0]
        total = calcular_total_semanal(recurso)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<15}{total:<15}{clasificacion}")


if __name__ == "__main__":
    generar_informe(horas_trabajadas)