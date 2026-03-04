# crear una funcion que que calcule el promedio de una lista de notas
def calcular_promedio_notas(notas):
    # extraer los elementos de una lista (recorrer una lista)
    
    acumulador=0
    for nota in notas:
        acumulador+=nota
    print(acumulador/len(notas))
    

calcular_promedio_notas([1, 1, 2, 4, 5])