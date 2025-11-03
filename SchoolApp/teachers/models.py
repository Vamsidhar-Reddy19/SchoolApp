from django.db import models

# Create your models here.
class Teacher(models.Model):
    name=models.CharField( max_length=50)
    subject=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=15)
    address=models.TextField()
    hire_date=models.DateField()

    def __str__(self):
        return self.name
    
class Teacher1(models.Model):
    name = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    hire_date = models.DateField()
    photo = models.ImageField(null=True, blank=True, upload_to='teachers/photos/')

    def __str__(self):
        return self.name