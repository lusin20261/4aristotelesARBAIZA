print("================================")
print("   MI CALCULADORA   ")
print("================================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3.multiplicar")
    print("4.dividisión")
    print("3. Salir")
    print("=============================")

    opcion = input("elige una opción: ")

    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la suma es:",num1+num2)
    elif opcion == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la resta es:",num1-num2)
    elif opcion == "3": 
        num1 = input("Ingresa el primer número: ")    
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la resta es:",num1*num2)
    elif opcion == "4":
        num1 = input("Ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la multiplicacion es:", num1/num2)
    elif opcion == "5":
        print("¡gracias por usar la calculadora!")
        break 

    else:
        print("opción incorrecta. Intenta de nuevo")



        


