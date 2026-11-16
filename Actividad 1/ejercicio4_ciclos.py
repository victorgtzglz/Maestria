# -----------------------------------------------------------------------------
# Ejercicio 4 - Ciclos
# Materia: Análisis Masivo de Datos
# -----------------------------------------------------------------------------

# a) Iterar de 0 a 10 (ciclo for)
print("a) De 0 a 10:")
for i in range(0, 11):
    print(i, end=" ")
print("\n")

# b) Iterar de 10 a 0 (ciclo while)
print("b) De 10 a 0:")
i = 10
while i >= 0:
    print(i, end=" ")
    i -= 1
print("\n")

# c) Triángulo con siete llamadas a print()
print("c) Triángulo:")
for i in range(1, 8):
    print("#" * i)
print()

# d) Cuadrado de 8 x 8 con ciclos anidados
print("d) Cuadrado con ciclos anidados:")
for fila in range(8):
    linea = ""
    for columna in range(8):
        linea += "#"
    print(linea)
print()

# e) Patrón de cuadrados (n x n = n²)
print("e) Patrón:")
for n in range(11):
    cuadrado = n ** 2
    print(f"{n} x {n} = {cuadrado}")
print()

# d) (segunda) Iterar una lista e imprimir sus elementos
print("d) Elementos de la lista:")
tecnologias = ["Python", "Numpy", "Pandas", "Django", "Flask"]
for tecnologia in tecnologias:
    print(tecnologia)
print()

# e) (segunda) Números pares de 0 a 100
print("e) Pares de 0 a 100:")
for n in range(0, 101):
    if n % 2 == 0:
        print(n, end=" ")
print("\n")

# f) Números impares de 0 a 100
print("f) Impares de 0 a 100:")
for n in range(0, 101):
    if n % 2 != 0:
        print(n, end=" ")
print()
