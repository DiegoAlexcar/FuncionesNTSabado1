#crear una funcion en python para crear una lista de n estudiantes que son diccionarios


#crear una lista de 20 notas asociadas a la eficiencia
#crear una lista de 20 notas asociadas al parecido
#crear una lista de 20 notas asociadas a la estabilidad
#crear una rutina para obtener el promedio de esas notas
#crear una rutina para calcular el ganador

from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista_notas
from funcionTres import calcular_promedio_notas 
from funcionCuatro import evaluar_bicicletas

# paso 1 crear el equipo
equipo = crear_lista_estudiantes(4)

# paso 2 evaluar los componentes de eficiencia estabilidad, parecido de la bicicleta

notasEficiencia=crear_lista_notas(50)
notasEstabilidad=crear_lista_notas(20)
notasParecido=crear_lista_notas(50)

# paso 3 calcular la nota promedio de cada componente

efciencia=calcular_promedio_notas(notasEficiencia)
estabilidad=calcular_promedio_notas(notasEstabilidad)
parecido=calcular_promedio_notas(notasParecido)

# paso 4 Evaluar la bicicleta
evaluacionfinal=evaluar_bicicletas(efciencia,estabilidad,parecido)

# paso 5 mostrar el resultado
print(f"el resultado del equipo q fue:(evaluacionfinal)")