from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.



class Customer(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField( max_length=10,null = True, default='9800000000')
    address = models.CharField(max_length=100,null=True, default='Kathmandu')
    password= models.CharField()
    isLogin= models.BooleanField(default="False")

class RoomModel(models.Model):
    roomTitle= models.CharField(max_length=100)
    location= models.CharField(max_length=100)
    price= models.FloatField()
    features= models.CharField(max_length=500)
    description= models.CharField(max_length=500)
    ownerName= models.CharField(max_length=100, default='Admin')
    ownerEmail= models.EmailField(max_length=255, default='Admin')
    ownerPhone= models.CharField(max_length=10, null=False, default='9800000000')
    
class InquiryModel(models.Model):
    email= models.EmailField()
    phone= models.CharField(max_length=10)
    message= models.CharField(max_length=500)
    
class Profile(models.Model):
    username  = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField( max_length=10,null = True, default='9800000000')
    address = models.CharField(max_length=100,null=True, default='Kathmandu')
    
class ImageModel(models.Model):
    room = models.ForeignKey(RoomModel, on_delete=models.CASCADE, related_name='images')
    image= models.ImageField(upload_to='rooms/')
    description= models.CharField(max_length=255)
    
    
    

        