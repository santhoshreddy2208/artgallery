from django.db import models
from django.contrib.auth.models import User

class userposts(models.Model):
    file_field = models.FileField(upload_to='uploads/')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    email = models.CharField(max_length=255)
    artname = models.CharField(max_length=255)
    artistname = models.CharField(max_length=255)
    materials = models.CharField(max_length=255)
    mobileno = models.CharField(max_length=15)
    upi_id = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='user_images/', blank=True, null=True)
    video = models.FileField(upload_to='user_videos/', blank=True, null=True)
    def __str__(self):
        return self.artname
class userprofile(models.Model):
    username = models.CharField(max_length=255)
    useremail = models.EmailField()
    userpassword = models.CharField(max_length=255)
    image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
# Create your models here.
class images:
    artname:str
    artistname:str
    price:int
    description:str
    materials:str
    image:str
    username:str
    userimage:str
    email:str
    pid:int
class Postvideos:
     artname:str
     artistname:str
     description:str
     materials:str
     video:str
     username:str
     userimage:str
class uploadeduserposts:
    image:int
    video:int
class BankDetails(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    credit_number = models.CharField(max_length=20, null=True, blank=True)  # Allow NULL values
    phone_number = models.CharField(max_length=15, null=True, blank=True)  # Allow NULL values
class orders:
    seller:str
    buyer:str
    pid:int
    date:int


    