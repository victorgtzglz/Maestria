# -----------------------------------------------------------------------------
# Ejercicio 3 - Estructuras de datos: diccionarios
# Materia: Análisis Masivo de Datos
# -----------------------------------------------------------------------------

# a) Diccionario vacío
perro = {}
print("a) Diccionario perro vacio:", perro)

# b) Agregar claves al diccionario perro
perro["nombre"] = "Solovino"
perro["color"] = "café"
perro["raza"] = "labrador"
perro["patas"] = 4
perro["edad"] = 3
print("b) Diccionario perro datos:", perro)

# c) Diccionario de estudiante
estudiante = {
    "nombre": "Manuel",
    "apellido": "Hernández",
    "sexo": "masculino",
    "edad": 40,
    "estado_civil": "soltero",
    "habilidades": ["Python", "SQL", "Oracle"],
    "pais": "México",
    "ciudad": "Ciudad de México",
    "direccion": "Av. Insurgentes Sur 123",
}
print("c) Diccionario estudiante:", estudiante)

# d) Longitud del diccionario (número de pares clave-valor)
print("d) Longitud:", len(estudiante))

# e) Valor de habilidades y su tipo de dato (debe ser list)
habilidades = estudiante["habilidades"]
print("e) Habilidades:", habilidades)
print("   Tipo de dato habilidades",   type(habilidades))

# f) Agregar una o dos habilidades
estudiante["habilidades"].extend(["C#","Java"])
print("f) Habilidades modificadas:", estudiante["habilidades"])

# g) Claves como lista
claves = list(estudiante.keys())
print("g) Claves:", claves)

# h) Valores como lista
valores = list(estudiante.values())
print("h) Valores:", valores)

# i) Diccionario convertido a lista de tuplas con items()
lista_tuplas = list(estudiante.items())
print("i) Lista de tuplas:", lista_tuplas)

# j) Eliminar uno de los elementos del diccionario
eliminado = estudiante.pop("estado_civil")
print(f"j) Se eliminó 'estado_civil' (valor: {eliminado}):", estudiante)

# k) Eliminar uno de los diccionarios completo
del perro
try:
    print(perro)
except NameError:
    print("k) El diccionario 'perro' fue eliminado y ya no existe.")
