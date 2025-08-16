from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def first_view(request):
    return HttpResponse('<h2>First View Response</h2>')

def second_view(request):
    return HttpResponse('<h2>SecondView Response</h2>')

def third_view(request):
    return HttpResponse('<h2>Third View Response</h2>')

def fourth_view(request):
    return HttpResponse('<h2>Fourth View Response</h2>')

def fifth_view(request):
    return HttpResponse('<h2>Fifth View Response</h2>')