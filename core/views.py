from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return HttpResponse("Welcome to the About page!")

def contact(request):
    return HttpResponse("Contact us!")