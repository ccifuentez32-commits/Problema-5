empleados = ["camilo", "marcela", "miguel", "alejandro"]
datos_empleados = []

for nombre in empleados:
    horas = []
    print("\nEmpleado:", nombre)

    for numero in range(1, 6):
        dato = int(input("Ingrese la hora " + str(numero) + ": "))
        horas.append(dato)

    datos_empleados.append([nombre] + horas)


def calcular_jornada(persona):
    total = sum(persona[1:6])

    if total > 40:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario normal"

    return total, jornada


print("\nReporte de horas semanales")

for persona in datos_empleados:
    total, jornada = calcular_jornada(persona)
    print(persona[0], "trabajó", total, "horas:", jornada)