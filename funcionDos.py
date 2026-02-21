#funcion para lista de n notas

import random
def crearListaNotas(numeroNotas):
    notas = [0]
    for _ in range(numeroNotas):
        nota=random.randint(1,5)
        notas.append(nota)
return notas