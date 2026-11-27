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

UNIVERSO = range(1, 26)

def simular_carton(jugada: set[int], categorias: dict) -> tuple[int, dict, dict]:
    total_ganado = 0
    premios_ganados = {}
    sorteos = {}  # Guarda los 14 números que salieron en cada uno de los 8 premios

    for nombre_juego, tabla_premios in categorias.items():
        sorteo = set(random.sample(UNIVERSO, 14))
        aciertos = len(jugada & sorteo)
        premio = tabla_premios.get(aciertos, 0)

        # Registramos el resultado del sorteo siempre, haya premio o no
        sorteos[nombre_juego] = {
            "numeros": sorted(sorteo),
            "aciertos": aciertos,
        }

        if premio > 0:
            total_ganado += premio
            premios_ganados[nombre_juego] = {
                "aciertos": aciertos,
                "premio": premio,
            }

    return total_ganado, premios_ganados, sorteos

def simular_n_cartones(jugada: set[int], n_cartones: int, categorias: dict, costo_carton: int) -> dict:
    gasto_total = n_cartones * costo_carton
    ganancia_total = 0
    conteo_premios = Counter()
    ultimo_sorteo = {}

    for _ in range(n_cartones):
        ganancia, detalle, sorteos = simular_carton(jugada, categorias)
        ganancia_total += ganancia
        ultimo_sorteo = sorteos  # Se queda con los 8 sorteos del último intento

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
        "ultimo_sorteo": ultimo_sorteo,
    }

mi_jugada = {1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 24, 25}
res = simular_n_cartones(mi_jugada, 1_000, CATEGORIAS_KINO, COSTO_CARTON)

print(f"Gasto: ${res['gasto_total']:,} | Ganancia: ${res['ganancia_total']:,} | Balance: ${res['balance']:+,}\n")

print(f"Números que salieron en el sorteo #{res['n_cartones']}:")
for juego, datos in res["ultimo_sorteo"].items():
    print(f"  - {juego} ({datos['aciertos']} aciertos): {datos['numeros']}")





