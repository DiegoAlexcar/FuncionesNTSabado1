def crearListaEstudiantes(numeroEstudiantes):
    estudiantes=[]
    for _ in rango(numeroEstudiantes):
        estudiante={}
        estudiante["id"]=input("Digita tu id: ")
        estudiante["nombre"]=input("Digita tus nombres: ")
        estudiante["documento"]=input("Digita tu documento: ")
        estudiante["semestre"]=input("Digita tu semestre: ")
        estudiantes.append(estudiante)
return estudiantes

