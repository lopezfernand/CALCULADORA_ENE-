def menu():
    print("1. suma")
    print("2 salir")
    op = input("Selecciona una opción: ")
    return op

def suma(a, b):
    return a + b

if __name__ == "__main__":
    print("*** CALCULADORA ***")

    while True:
        op = menu()

        if op == '1':
            a = int(input("Ingresa el primer número => "))
            b = int(input("Ingresa el segundo número => "))
            print(f"La suma de {a} + {b} = {suma(a, b)}")

        elif op == '2':
            print("*** B Y E ***")
            break

        else:
            print("*** Opción incorrecta, intentelo de nuevo ***")