from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def hell(request):
    if request.method == "GET":
        return HttpResponse("this is the first response")
