from django.http import HttpResponse as http
from django.shortcuts import render

def home (request):
    return http('<h1> Hello, welcome to my blog ! </h1>')

def about (request):
    return render(request, 'index.html')