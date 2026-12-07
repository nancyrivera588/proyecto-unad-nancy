sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 6],
    [105, 30, 15],
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("ID Cliente | Clasificación")
for id_cliente, duracion, clics in sesiones:
    print(f"{id_cliente} | {clasificar_compromiso(duracion, clics)}")
