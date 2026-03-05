from django.http import HttpResponse

def inicio(request):
    return HttpResponse("¡Bienvenido a la página de inicio!")

def gato(request):
    return HttpResponse("Miau, este es el gato.")

def perro(request):
    return HttpResponse("Guau, Soy un perro.")
    