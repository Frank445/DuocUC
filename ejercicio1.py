print("CALCULADORA")
print("-"*50)
num1 = int(input("Ingrese un numero: "))
num2 = int(input("Ingrese otro numero: "))
num3 = int(input("Ingrese el ultimo numero: "))
print("-"*50)
while True:
    print("Menu de opciones")
    print("1. Sumar")
    print("2. Restar")
    print("3. Dividir")
    print("4. Multipliar")
    print("-"*50)
    opc = int(input("Ingrese la opcion a ejecutar: "))
    if opc == 1:
        print("La suma es: ", num1 + num2 + num3)
        break
    elif opc == 2:
        print("La resta es: ", num1 - num2 - num3)
        break
    elif opc == 3:
        print("La division es: ", num1 / num2 / num3)
        break
    elif opc == 4:
        print("La multiplicacion es: ", num1 * num2 * num3)
        break
