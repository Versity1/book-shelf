from django.shortcuts import render
from django.http import HttpResponse



# Create your views here.
def home(request):
    return HttpResponse('Welcome to the home page')

def about(request):
    context = {"users": users}
    return render(request, 'index.html', context)