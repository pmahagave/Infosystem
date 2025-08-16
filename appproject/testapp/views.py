from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def wish_view(request):
    return HttpResponse('Hello')
def wish_view2(request):
    return HttpResponse('Hello 2')