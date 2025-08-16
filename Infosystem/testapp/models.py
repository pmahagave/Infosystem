from django.db import models

# Create your models here.
class students(models.Model):
    rollno=models.IntegerField()
    name=models.CharField(max_length=210)
    dob=models.DateField()
    marks=models.IntegerField()
    email=models.EmailField()


