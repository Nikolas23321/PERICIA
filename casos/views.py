from django.shortcuts import render

def casos(request):
    return render(request, 'casos/casos.html')

def lista(request):
    return render(request, 'casos/lista.html')

def detalhe(request):
    return render(request, 'casos/detalhe.html')

def novo(request):
    return render(request, 'casos/novo.html')
# Create your views here.
