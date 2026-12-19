from django.db import models


class Login(models.Model):
    lemail = models.CharField(max_length=254)
    lpassword = models.CharField(max_length=128)


class Contactus(models.Model):
    customer_name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    email_id = models.CharField(max_length=254)
    query_text = models.CharField(max_length=500)


class Booking(models.Model):
    location = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)


class Payment(models.Model):
    name = models.CharField(max_length=100)
    card = models.CharField(max_length=30)
    number = models.CharField(max_length=19)
    expiry = models.CharField(max_length=7)
    ccv = models.CharField(max_length=4)


class Signin(models.Model):
    suname = models.CharField(max_length=100)
    suemail = models.CharField(max_length=254)
    supassword = models.CharField(max_length=128)


# Create your models here.
