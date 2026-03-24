from django.db import models

class Images(models.Model):
    tittle = models.CharField(max_length=100)
    image = models.ImageField(upload_to='picture/')

class Videos(models.Model):
    tittle = models.CharField(max_length=100)
    video = models.FileField(upload_to='videos/')
    
    

class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    phone = models.CharField(max_length=10)
    email = models.EmailField()
    date = models.DateField()
