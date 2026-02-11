from django.shortcuts import render


def info(request):
    return render(request, 'info.html')
def index(request):
    return render(request, 'index.html')


def info(request):
    return render(request, 'info.jinja')
def index(request):
    return render(request, 'index.jinja')

# Create your views here.
