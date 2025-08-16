from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.
def datetime_info(request):
    date=datetime.datetime.now()
    h=int(date.strftime('%H'))
    msg='<h1>Hello Guest Very'
    if h<12:
        msg=msg+'good Morning'
    elif h>12 and h<16:
        msg=msg+'Good Afternoon'
    elif h>16 and h<21:
        msg=msg + 'Good Evening'
    else:
        msg=msg + 'Good Night'
    msg=msg +'</h1><hr>'
    msg=msg + '<h1>Now server time is:'+str(date)+'</h1>'
    return HttpResponse(msg)