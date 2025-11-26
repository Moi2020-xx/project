from django.shortcuts import render

def inicio(request):
    return render(request, "inicio.html")

# def index(request):
#     return render(request, "app1.index.html")


