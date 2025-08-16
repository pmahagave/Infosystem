from django.shortcuts import render
from .models import students
# Create your views here.
def student_view(request):
    std_list=students.objects.all()
    my_dict={'std_list':std_list}
    return render(request ,'std.html',context=my_dict)