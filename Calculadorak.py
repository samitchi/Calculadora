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
calculadorak(valor1, valor2, "suma")
calculadorak(valor1, valor2, "resta")
calculadorak(valor1, valor2, "multiplicacion")  
calculadorak(valor1, valor2, "division")
print("Gracias por usar mi calculadora😊😊😊")