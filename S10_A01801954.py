#Ejercicio 1- Pedir al usuario cantidad de donas 
donas = int(input("Por favor, introduce la cantidad de donas que deseas comprar: "))
#Ejercicio 2- print(con 36 donas alcanza para 3 docenas)
print("Con " + str(donas) + " donas alcanza para " + str(donas // 12) + " docenas")
input()
#Ejercicio 3- pedir al usuario dos numeros 
num1 = int(input("Por favor, introduce el primero numero: "))
num2 = int(input("Por favor, introduce el segundo numero: "))
#Ejercicio 4- calcula y muestra en la terminal el residuo de la division entre ambos numeros
residuo = num1 % num2
print("El residuo de la division entre " + str(num1) + " y " + str(num2) + " es: " + str(residuo))
input()
#Ejercicio 5- pedir al usuario cantidad de segundos
segundos = int(input("Por favor, introduce la cantidad de segundos que deseas convertir: "))
#Ejercicio 6- calcula y muestra en la terminal su equivalente en horas, minutos y segundos
horas = segundos // 3600
minutos = (segundos % 3600) // 60
seg = segundos % 60
print(str(segundos) + " segundos son equivalentes a: " + str(horas) + " horas, " + str(minutos) + " minutos y " + str(seg) + " segundos.")
