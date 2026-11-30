from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'app/home.html')
def register(request):
    return render(request, 'app/register.html')
def login(request):
    return render(request, 'app/login.html')