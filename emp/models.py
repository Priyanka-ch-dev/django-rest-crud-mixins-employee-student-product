from django.db import models

# Create your models here.


class Employee(models.Model):
    ename = models.CharField(max_length=100,null=True,blank=True)
    job = models.CharField(max_length=100,null=True,blank=True)
    sal = models.IntegerField(null=True,blank=True)

    def _str_(self):
        return self.ename