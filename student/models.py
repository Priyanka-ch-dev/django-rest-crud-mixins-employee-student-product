from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100,null=True,blank=True)
    age = models.IntegerField(null=True,blank=True)
    std = models.IntegerField(null=True,blank=True)
    marks = models.IntegerField(null=True,blank=True)
    grade = models.CharField(max_length=80,null=True,blank=True)

    def _str_(self):
        return self.name