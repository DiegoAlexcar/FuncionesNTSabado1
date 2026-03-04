
# crear una lista de 500 notas(1,5)
#Mock

import random
notas=[]
for i in range (5):
    #notas = []# si no se declara la variable fuera del for solo va imprimir un valor
    nota=random.randint(1,5)# elegir un numero entre 1 a 5
    # llenar una lista
    notas.append(nota)# se agrega dentro de las notas nota con append agrega al final
print(notas) # en la misma linea que for para que me imprima


# manipulando  listas con python
notas.insert(1,80)# insert agreaga a la lista si lo quiere en una posicion se quiere insert en que indeice y que valor
notas.remove(80)
notas.pop(0)
notas.sort(reverse=True)
notas.clear()
print(notas)