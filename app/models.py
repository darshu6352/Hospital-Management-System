from django.db import models

# Create your models here.

class Doctor(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    hospital = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    timing = models.CharField(max_length=100)
    address = models.TextField(default="")
    image = models.ImageField(upload_to='doctors/')



class Patient(models.Model):
    name = models.CharField(max_length=100)
    number = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()
    disease = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Problems(models.Model):
    BODY_CHOICES = [
        ('head', 'Head'),
        ('chest', 'Chest'),
        ('legs', 'Legs'),
    ]

    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to='products/')
    solution = models.TextField()
    Information = models.TextField()
    body_part = models.CharField(max_length=20, choices=BODY_CHOICES)
  
    def __str__(self):
        return self.name
