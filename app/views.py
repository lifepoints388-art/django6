from django.shortcuts import render

# Create your views here.
def func(req):
    return render(req,  'index.html')