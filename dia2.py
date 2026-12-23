#/////////////////////////////////////////////////Ejercicio 1
def es_mayor_de_edad(edad): #Defino funcion
    if edad >= 18:          #creo condicional para la edad
        edad = True
    else: 
        edad =False
    return edad

resultado= es_mayor_de_edad(float(input("Buenas ingrese la edad: ")))
print(resultado)

#/////////////////////////////////////////////////Ejercicio 2
def calificar(nota):
    if nota >= 9:
        return "Excelente"
    elif nota >= 6:
        return "Aprobado"
    else:
        return "Desaprobado"

resultado =calificar(float(input("Ingrese el valor de la nota: ")))
print(resultado)

#/////////////////////////////////////////////////Ejercicio 3
notas =[8,5,9,6,10,4]
#3a
print("La cantidad de numeros es: ",len(notas))
#3b
promedio = (sum(notas)/len(notas))
print("El promedio es: ",promedio )
#3c
maximo = max(notas)
print("El maximo es: ",maximo)
minimo =min(notas)
print("El minimo es: ",minimo)
#3d
notas.append(7)
promedio = (sum(notas)/len(notas))
print("El promedio nuevo es: ",promedio)

#/////////////////////////////////////////////////Ejercicio 4
alumno={"nombre": "Leandro", "notas":[8,5,9,10]}
#4a
print(alumno["nombre"])
#4b
print(alumno["notas"][0])
#4c
alumno["aprobado"] = True
#4d
print(alumno)

#/////////////////////////////////////////////////Ejercicio 5
def aprobar_materias(notas): 
    #notas=[8,7,9]
    prom  = (sum(notas)/len(notas))
    
    if prom >= 6:
        estado="Aprobado"
    else:
        estado ="Desaprobado"
    return {"promedio": prom, "estado": estado}

print(aprobar_materias([8,7,9]))
print(aprobar_materias([2,5,4]))