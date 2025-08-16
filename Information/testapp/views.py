from django.shortcuts import render

# Create your views here.
def moviesInfo(request):
    my_dict={'head msg':'Movies Information',
       'sub_msg1':'sonali getting cured',
       'sub_msg2':'hello how are you',}
    return render(request,'testapp/news.html',my_dict)

def sportsInfo(request):
    my_dict={'head msg':'Sports Information',
             'sub_msg1':'Anushka sharma fliring like anything',
             'sub_msg2':'kohli Updating in game anything can happened',}
    return render(request, 'testapp/news.html', my_dict)

def politicsinfo(request):
    my_dict={'head_msg':'Politics information',
             'sub_msg1':'Achhe Din Aaayege',
             'sub_msg2':'Rupee Value now ',}
    return render(request, 'testapp/news.html', my_dict)

def index(request):
    return render(request,'testapp/index.html')