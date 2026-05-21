# Matriz de sesiones de clientes
# Formato:
# [ID Cliente, Duración (segundos), Eventos Clics]


sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 7],
    [105, 30, 10]
]


# Módulo para clasificar el compromiso


def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"



# Generación del informe


print("INFORME DE COMPROMISO \n")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente {id_cliente}: {clasificacion}")
