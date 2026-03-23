from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello! tested that the function name 'index' could be anyting")
