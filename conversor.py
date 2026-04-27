# Trabajo practico de Matematicas UTN 
# Autor Alejandro G Mazzaforte Com 4

#declaramos globalmente la variable de entrada y salida del while
opcion = 0

while opcion != 10:
    opcion = input("""
Ingrese la opcion deseada:
    1 para ingresar un número decimal
    2 para ingresar un número binario
    3 para ingresar un número octal
    4 para ingresar un número hexadecimal
    10 para salir
    """)
    while not opcion.isdigit() or opcion not in ['1', '2', '3', '4', '10']:
        opcion = input("""Opcion no valida, ingrese una opcion correcta:
    1 para ingresar un número decimal
    2 para ingresar un número binario
    3 para ingresar un número octal
    4 para ingresar un número hexadecimal
    10 para salir
    """)
    