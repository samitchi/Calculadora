def calculadorak(num1, num2, operacion):
    if operacion == "suma":
       print("El resultado de la suma es:", num1 + num2)
    elif operacion == "resta":
        print("El resultado de la resta es:", num1 - num2)
    elif operacion == "multiplicacion":
        print("El resultado de la multiplicación es:", num1 * num2)
    elif operacion == "division":
        if num2 != 0:
            print("El resultado de la división es:", num1 / num2)
        else:
           print("Error: División por cero")
    else:
        print("Operación no válida")

valor1 = float(input("Ingrese el primer número: "))
valor2 = float(input("Ingrese el segundo número: "))

print("¿Qué operación quieres realizar?")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")

operaciones = {
    "1": "suma",
    "2": "resta",
    "3": "multiplicacion",
    "4": "division"
}

opcion = input("Elige una opción (1-4): ")
operacion = operaciones.get(opcion)

if operacion:
    calculadorak(valor1, valor2, operacion)
else:
    print("Opción no válida")

# calculadorak(valor1, valor2, "suma")
# calculadorak(valor1, valor2, "resta")
# calculadorak(valor1, valor2, "multiplicacion")  
# calculadorak(valor1, valor2, "division")

print("Gracias por usar mi calculadora😊😊😊")