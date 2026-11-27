import random
from collections import Counter

COSTO_CARTON = 3_500

# Solo categorías que se sortean con 14 números del 1 al 25
CATEGORIAS_KINO = {
    "Kino": {
        14: 1_000_000_000,  # Pozo acumulado promedio aprox.
        13: 1_000_000,
        12: 10_000,
        11: 3_500,
        10: 1_000,
    },
    "ReKino": {
        14: 400_000_000,
    },
    "RequeteKino": {
        14: 250_000_000,
    },
    "Chao Jefe ($2M x 50 años)": {
        14: 1_200_000_000,  # Equivalente total: 2M * 12 meses * 50 años
    },
    "Chao Jefe ($3M x 30 años)": {
        14: 1_080_000_000,  # Equivalente total: 3M * 12 meses * 30 años
    },
    "Chanchito Regalón": {
        14: 200_000_000,
    },
    "Combo Marraqueta": {
        14: 120_000_000,    # Valor referencial (casa + auto + bono)
    },
    "Premios Especiales (Camioneta)": {
        14: 35_000_000,     # Valor referencial del vehículo
    },
}


UNIVERSO = range(1, 26)  # Números posibles: del 1 al 25 (el 26 no se incluye)

def simular_carton(jugada: set[int], categorias: dict) -> tuple[int, dict]:
    """
    Simula un cartón completo contra todas las categorías de 14 números.
    Retorna el total ganado y un diccionario con los premios obtenidos.
    """
    total_ganado = 0
    premios_ganados = {}

    for nombre_juego, tabla_premios in categorias.items():
        # 1. Generar 14 números ganadores sin repetición y convertirlos a set
        sorteo = set(random.sample(UNIVERSO, 14))

        # 2. Contar coincidencias usando intersección de conjuntos (&)
        aciertos = len(jugada & sorteo)

        # 3. Consultar si esa cantidad de aciertos tiene premio
        premio = tabla_premios.get(aciertos, 0)

        # 4. Acumular solo si hubo ganancia
        if premio > 0:
            total_ganado += premio
            premios_ganados[nombre_juego] = {
                "aciertos": aciertos,
                "premio": premio,
            }

    return total_ganado, premios_ganados

def simular_n_cartones(
    jugada: set[int],
    n_cartones: int,
    categorias: dict,
    costo_carton: int
) -> dict:
    """
    Simula N cartones del Kino y devuelve un resumen financiero y de premios.
    """
    gasto_total = n_cartones * costo_carton
    ganancia_total = 0
    conteo_premios = Counter()

    for _ in range(n_cartones):
        ganancia, detalle = simular_carton(jugada, categorias)
        ganancia_total += ganancia

        for juego, info in detalle.items():
            clave = f"{juego} ({info['aciertos']} aciertos)"
            conteo_premios[clave] += 1

    balance = ganancia_total - gasto_total
    retorno_pct = (ganancia_total / gasto_total * 100) if gasto_total > 0 else 0.0

    return {
        "n_cartones": n_cartones,
        "gasto_total": gasto_total,
        "ganancia_total": ganancia_total,
        "balance": balance,
        "retorno_pct": retorno_pct,
        "conteo_premios": conteo_premios,
    }

mi_jugada = {1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 24, 25}
resultado = simular_n_cartones(mi_jugada, 1_000, CATEGORIAS_KINO, COSTO_CARTON)

print(f"Cartones jugados : {resultado['n_cartones']:,}")
print(f"Gasto total      : ${resultado['gasto_total']:,}")
print(f"Ganancia total   : ${resultado['ganancia_total']:,}")
print(f"Balance neto     : ${resultado['balance']:+,}")
print(f"Retorno (ROI)    : {resultado['retorno_pct']:.2f}%\n")

print("Desglose de premios:")
for premio, cantidad in resultado["conteo_premios"].most_common():
    print(f"  - {premio}: {cantidad} veces")





