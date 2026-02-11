# from django.shortcuts import render
# from django.http import HttpResponse

# # create a simple view

# def index(request):
#     return HttpResponse("Hello from Polls app")





from django.http import HttpResponse
from django.template import loader
from .models import users

def index(request):
    myusers = users.objects.all().values()
    template = loader.get_template('user_list.html')
    context = {
        'myusers': myusers,
    }
    return HttpResponse(template.render(context, request))