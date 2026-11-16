# -----------------------------------------------------------------------------
# Ejercicio 2 - Área y circunferencia de un círculo
# Materia: Análisis Masivo de Datos
# -----------------------------------------------------------------------------
import math

radio = 30  # metros

# a) Área del círculo: π * r²
area_of_circle = math.pi * radio ** 2

# b) Circunferencia del círculo: 2 * π * r
circum_of_circle = 2 * math.pi * radio

print(f"Radio: {radio} mts")
print(f"a) Área:          {area_of_circle:,.2f} mts cuadrados")
print(f"b) Circunferencia: {circum_of_circle:,.2f} mts")
print()

# c) Radio capturado por el usuario.
#    Se valida con try/except para no detener el programa si escribe algo
#    que no es número, y se rechazan radios negativos.
while True:
    try:
        radio_usuario = float(input("c) Escribe el radio del círculo en metros: "))
        if radio_usuario < 0:
            raise ValueError("el radio no puede ser negativo")
        break
    except ValueError as error:
        print(f"   Valor no válido ({error}). Intenta de nuevo.")

area_usuario = math.pi * radio_usuario ** 2
print(f"   Área de un círculo con radio {radio_usuario} mts: {area_usuario:,.2f} mts cuadrados")
