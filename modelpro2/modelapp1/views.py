from django.shortcuts import render
from .models import employee
# Create your views here.
def employee_view(request):
    emp_list=employee.objects.all()
    my_dict={'emp_list':emp_list}
    return render(request,'emp.html',context=my_dict)
