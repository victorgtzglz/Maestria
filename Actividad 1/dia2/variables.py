# -----------------------------------------------------------------------------
# Ejercicio 1 - Tipos, expresiones y variables
# Materia: Análisis Masivo de Datos
# -----------------------------------------------------------------------------

# b) Comentario
# Día 2: 30 días de programación en Python

# c) a g) Variables de tipo cadena (str)
nombre = "Manuel"
apellido = "Gonzalez"
nombre_completo = nombre + " " + apellido   
pais = "México"
ciudad = "Ciudad de México"

# h) e i) Variables de tipo entero (int)
edad = 48
anio = 2026

# j) a l) Variables de tipo booleano (bool)
is_married = False
is_true = True
is_light_on = False

# m) Longitud del nombre con la función incorporada len()
longitud_nombre = len(nombre)

# n) Declaración de los números
num_one = 5
num_two = 4

# o) a u) Operaciones aritméticas
total = num_one + num_two             # suma
diff = num_one - num_two              # resta
producto = num_two * num_one           # multiplicación
division = num_one / num_two          # división (resultado float)
resto = num_two % num_one         # módulo: residuo de num_two / num_one
exp = num_one ** num_two              # potencia: num_one elevado a num_two
floor_division = num_one // num_two   # división de piso (entera)

# Salida para comprobar los resultados y sus tipos
print("Nombre completo:", nombre_completo)
print("País:", pais, "| Ciudad:", ciudad)
print("Edad:", edad, "| Año:", anio)
print("is_married:", is_married, "| is_true:", is_true, "| is_light_on:", is_light_on)
print(f"Longitud del nombre '{nombre}':", longitud_nombre)
print()
print("Tipos:", type(nombre), type(edad), type(is_married))
print()
print(f"total          = {num_one} + {num_two}  = {total}")
print(f"diff           = {num_one} - {num_two}  = {diff}")
print(f"product        = {num_two} * {num_one}  = {producto}")
print(f"division       = {num_one} / {num_two}  = {division}")
print(f"remainder      = {num_two} % {num_one}  = {resto}")
print(f"exp            = {num_one} ** {num_two} = {exp}")
print(f"floor_division = {num_one} // {num_two} = {floor_division}")
