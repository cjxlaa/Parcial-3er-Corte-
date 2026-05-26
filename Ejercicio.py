# Equipos del grupo
equipos = {
    "Colombia": 0,
    "Brasil": 0,
    "Argentina": 0,
    "Ecuador": 0
}

# Cantidad de partidos
partidos = int(input("Ingrese cantidad de partidos: "))

for i in range(partidos):
    print(f"\nPartido {i+1}")

    equipo1 = input("Equipo 1: ")
    equipo2 = input("Equipo 2: ")

    goles1 = int(input(f"Goles de {equipo1}: "))
    goles2 = int(input(f"Goles de {equipo2}: "))

    if goles1 > goles2:
        equipos[equipo1] += 3
        print(f"Gana {equipo1}")

    elif goles2 > goles1:
        equipos[equipo2] += 3
        print(f"Gana {equipo2}")

    else:
        equipos[equipo1] += 1
        equipos[equipo2] += 1
        print("Empate")

# Mostrar tabla
print("\nTABLA DE POSICIONES")

tabla = sorted(equipos.items(), key=lambda x: x[1], reverse=True)

for posicion, (equipo, puntos) in enumerate(tabla, start=1):
    print(f"{posicion}. {equipo} - {puntos} puntos")