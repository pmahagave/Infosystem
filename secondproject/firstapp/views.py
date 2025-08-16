from django.shortcuts import render
from django.http import HttpResponse

import datetime

# Create your views here.
def time_info(request):
    date=datetime.datetime.now()
    msg="<h1>hello Good Morning</h1>"
    msg='<h2>Now the server time is:'+str(date)+'</h2>'
    return HttpResponse(msg)