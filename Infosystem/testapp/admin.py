from django.contrib import admin
from testapp .models import students
# Register your models here.
class StudentAdmin(admin.ModelAdmin):
 list_display = ['rollno','name','dob','marks','email']
admin.site.register(students,StudentAdmin)