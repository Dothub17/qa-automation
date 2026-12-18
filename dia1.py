nombre = "Leandro"
edad ="40"
Dojo = True
print(f"Soy {nombre}, tengo {edad} años y estoy en el Dojo: {Dojo}")

print(f"Buenas, ingrese el valor de la nota = ")
nota= float(input("Ingrese la nota: "))

if nota >= 9:
    print("Excelente")
elif nota >= 6:
        print("Aprobado")
else:
          print("Desaprobado")

for numero in range(1,11):
       print("Los numeros son: ",(numero))

for numero in range(0,21,2):
        print("Los numeros pares son: ",(numero))
#///////////////////////////
for numero in range(1,16):
    if numero %3 ==0 and numero %5 ==0:
               print("FizzBuzz", (numero))
    elif numero%3 ==0:
           print("Fizz", (numero))
    elif numero %5 ==0:
           print("Buzz", (numero))
    
    else:
           print("El numero no es divisible por 3 ni por 5: ",(numero))