from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index_view(request):
    return HttpResponse('hello')
    #return render(request,'index.html')

def register_view(request):
    return HttpResponse('register page.')   
    
def login_view(request):
    return HttpResponse('login page')    