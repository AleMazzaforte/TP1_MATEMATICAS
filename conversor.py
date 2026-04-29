# Trabajo practico de Matematicas UTN 
# Autor Alejandro G Mazzaforte Com 4

# Saludo de bienvenida
print("Bienvenido al conversor de bases numericas. Este programa le permitira convertir numeros binarios, octales y hexadecimales a su equivalente decimal.")
# Declaracion de variables globales
base = 0
numero_a_convertir = 0

digitos_binario = "01"
digitos_octal = "01234567"
digitos_hexadecimal = "0123456789ABCDEF"

# Función general para calcular el equivalente decimal
def calculo_decimal(numero, base):
    
    digitos = control_digitos(str(base))  
    numero = numero.upper()
    resultado = 0
    
    for i in range(len(numero)):
        valor = digitos.index(numero[-i-1])
        resultado += valor * (int(base) ** i)
    
    return resultado


def control_digitos(base):
    match base:
        case "2":
            digitos_correctos = digitos_binario
            return digitos_correctos
        case "8":
            digitos_correctos = digitos_octal
            return digitos_correctos
        case "16":
            digitos_correctos = digitos_hexadecimal
            return digitos_correctos
        

base = input("Ingrese la base (2, 8, 16): ").strip()
while not base.isdigit() or base not in ['2', '8', '16']:
    print("Valor incorrecto, por favor ingrese una base correcta.")
    base = input("Ingrese la base (2, 8, 16): ")


def pedir_y_validar_numero(mensaje, digitos_correctos):
    while True:
        numero = input(mensaje).strip()
        numero = numero.upper()  
        valido = True
        for caracter in numero:
            if caracter not in digitos_correctos:
                valido = False
                break
        if valido:
            return numero
        else:
            print(f"Dígito no válido. Use solo: {digitos_correctos}")


digitos_correctos = control_digitos(base) 
numero_a_convertir = pedir_y_validar_numero("Ingrese el número: ", digitos_correctos)
   
    

resultado = calculo_decimal(numero_a_convertir, base)

print(f"El equivalente decimal de {numero_a_convertir} es {resultado}")


print("Gracias por usar el conversor de bases numericas. Hasta luego!")