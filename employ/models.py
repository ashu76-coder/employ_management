from django.db import models

# Create your models here.
class employ(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    mother_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    email = models.EmailField()
    salary = models.IntegerField()
