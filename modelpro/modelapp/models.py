from django.db import models

# Create your models here.
class Student(models.Model):
    Sname=models.CharField(max_length=20)
    Sroll=models.IntegerField()
    Smark=models.FloatField()
    Sage=models.IntegerField()
