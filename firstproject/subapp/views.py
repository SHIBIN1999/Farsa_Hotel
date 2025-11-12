from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def menu(request):
    return render(request,'menu.html')

def home(request):
    return render(request,'index.html')

def book(request):
    return render(request,'book.html')

def about(request):
    return render(request,'abount.html')
