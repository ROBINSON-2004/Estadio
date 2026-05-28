from django.shortcuts import render

#3333333 Ruta de inicio de la app Nomina
def inicio(request):
    #Presentando en pantalla el contenido de inicio s
    return render(request, 'inicio.html')
#Contenido de la pagina historia de la app Nomina
def historia(request):
    return render(request, 'historia.html')
def galeria(request):
    return render(request, 'galeria.html')

def nuevoEstadio (request):
    return render(request, 'nuevoEstadio.html')