from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello, World! This is the home page.")
    return render(request, '../templates/website/index.html')

def about(request):
    return HttpResponse("Hello, World! This is the about page.")

def contact(request):
    return HttpResponse("Hello, World! This is the contact page.")
