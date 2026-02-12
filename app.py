def menu():
    print("1. suma")
    print("2 resta")
    print("3 división")
    print("4 multiplicación")
    print("5 salir")
    op = input("Selecciona una opción: ")
    return op

def leer_numero(mensaje):
    while True:
        valor = input(mensaje)
        try:
            return float(valor)
        except ValueError:
            print("*** Error: ingresa un número válido ***")

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def division(a, b):
    if b == 0:
        return "Error: no se puede dividir entre 0"
    return a / b

def multiplicacion(a, b):
    return a * b

if __name__ == "__main__":
    print("*** CALCULADORA ***")

    while True:
        op = menu()

        if op == '1':
            a = leer_numero("Ingresa el primer número => ")
            b = leer_numero("Ingresa el segundo número => ")
            print(f"La suma de {a} + {b} = {suma(a, b)}")

        elif op == '2':
            a = leer_numero("Ingresa el primer número => ")
            b = leer_numero("Ingresa el segundo número => ")
            print(f"La resta de {a} - {b} = {resta(a, b)}")

        elif op == '3':
            a = leer_numero("Ingresa el primer número => ")
            b = leer_numero("Ingresa el segundo número => ")
            print(f"La división de {a} / {b} = {division(a, b)}")

        elif op == '4':
            a = leer_numero("Ingresa el primer número => ")
            b = leer_numero("Ingresa el segundo número => ")
            print(f"La multiplicación de {a} * {b} = {multiplicacion(a, b)}")

        elif op == '5':
            print("*** B Y E ***")
            break

        else:
            print("*** Opción incorrecta, intentelo de nuevo ***")