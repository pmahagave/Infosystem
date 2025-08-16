from django.shortcuts import render
import datetime
import random
# Create your views here.
def result_view(request):
    msg_list=[
        'The golden days ahead',
        'Better to sleep  time even in office'
        'Tomorrow will be the best day of your life'
        'Very soon u will get the job'
    ]
    names_list = ['Sunny','Malika','Katrina','Rashi']
    time = datetime.datetime.now()
    h=int(time.strftime('%H'))
    if h<12:
        s='Good Morning'
    elif h<16:
        s="Good Afternoon"
    elif h<21:
        s="Good Evening"
    else:
        s="Good Night"
    name = random.choice(names_list)
    msg = random.choice(msg_list)
    my_dict={'time':time,'name':name,'msg':msg,'wish':s}
    return render(request,'testapp/astrology.html',my_dict)