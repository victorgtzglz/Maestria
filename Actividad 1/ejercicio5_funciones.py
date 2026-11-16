# -----------------------------------------------------------------------------
# Ejercicio 5 - Funciones
# Materia: Análisis Masivo de Datos
# -----------------------------------------------------------------------------
import math
import cmath


# a) y h) Suma de dos números. Recibe dos números y devuelve su suma
def add_two_numbers(a, b):
    return a + b


# b) e i) Área de un círculo: π x r x r
#Devuelve el área de un círculo de radio r
def area_del_circulo(r):
    if r < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * r * r


# c) y j) Suma de un número arbitrario de argumentos con validación de tipos
def add_all_nums(*nums):
    suma = 0
    for valor in nums:
        if isinstance(valor, (int, float)):
            suma += valor
        else:
            return ("Error. todos deben ser numéricos.")
    return sum(nums)


# d) y k) Conversión de °C a °F: °F = (°C x 9/5) + 32
def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# e) y l) Soluciones de la ecuación cuadrática ax² + bx + c = 0
def solve_quadratic_eqn(a, b, c):
    if a == 0:
        if b == 0:
            raise ValueError("Con a = 0 y b = 0 no es una ecuación válida.")
        return {-c / b}                       # caso lineal: bx + c = 0
    discriminante = b ** 2 - 4 * a * c
    if discriminante >= 0:
        raiz = math.sqrt(discriminante)
    else:
        raiz = cmath.sqrt(discriminante)      # raíz de número negativo
    x1 = (-b + raiz) / (2 * a)
    x2 = (-b - raiz) / (2 * a)
    return {x1, x2}                           # conjunto: elimina duplicados


# f) y m) Imprimir cada elemento de una lista
# Imprime cada elemento de la lista en una línea
def print_list(lista):
    for elemento in lista:
        print(elemento)


# g) y n) Invertir una lista usando ciclos
def lista_inversa(matriz):
    invertida = []
    for i in range(len(matriz) - 1, -1, -1):
        invertida.append(matriz[i])
    return invertida


# ------------------------- Pruebas de las funciones -------------------------
if __name__ == "__main__":
    print("a/h) add_two_numbers(5, 4) =", add_two_numbers(5, 4))

    print(f"b/i) area_del_circulo(30) = {area_del_circulo(30):,.2f}")
    try:
        area_del_circulo(-3)
    except ValueError as e:
        print("     area_del_circulo(-3) ->", e)

    print("c/j) add_all_nums(1, 2, 3.5, 10) =", add_all_nums(1, 2, 3.5, 10))
    print("     add_all_nums(1, 'dos', 3) ->", add_all_nums(1, "dos", 3))

    print("d/k) convert_celsius_to_fahrenheit(0)   =", convert_celsius_to_fahrenheit(0))
    print("     convert_celsius_to_fahrenheit(100) =", convert_celsius_to_fahrenheit(100))

    print("e/l) x² - 3x + 2 = 0  ->", solve_quadratic_eqn(1, -3, 2))
    print("     x² + 2x + 1 = 0  ->", solve_quadratic_eqn(1, 2, 1))
    print("     x² + 2x + 5 = 0  ->", solve_quadratic_eqn(1, 2, 5))

    print("f/m) print_list(['Python', 'Numpy', 'Pandas']):")
    print_list(["Python", "Numpy", "Pandas"])

    print("g/n) lista_inversa([1, 2, 3, 4, 5]) =", lista_inversa([1, 2, 3, 4, 5]))
    print("     lista_inversa(['A', 'B', 'C']) =", lista_inversa(["A", "B", "C"]))
