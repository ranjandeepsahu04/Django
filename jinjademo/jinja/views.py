from django.shortcuts import render

# Django template view
def django_template_view(request):
    return render(request, 'home.html')


# Jinja template view
def jinja_template_view(request):
    return render(request, 'jinja_home.html', using='jinja2')
