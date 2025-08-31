from django.shortcuts import render

# Create your views here.
def show_services(request):
    return(render(request,'static/show_services.html'))