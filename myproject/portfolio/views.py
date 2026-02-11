from django.shortcuts import render
from django.http import HttpResponse

def portfolio(request):
    return HttpResponse("This is my portfolio page.")
def contact(request):
    return HttpResponse("+91 9348145818")
def about(request):
    return HttpResponse("about us")

# Create your views here.
