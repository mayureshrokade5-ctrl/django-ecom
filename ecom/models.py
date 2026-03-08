import datetime

from django.db import models
from django.contrib.auth.forms import  UserCreationForm
from django.contrib.auth.models import User
from django import forms
from django.db.models import CASCADE


# Create your models here.
class Category(models.Model):

    name=models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Sub_Category(models.Model):

    name=models.CharField(max_length=200)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class Brand(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    Availability=(('In Stock','In Stock'),('Out of Stack','Out of Stack'))
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    sub_category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE)
    brand=models.ForeignKey(Brand,on_delete=models.CASCADE,null=True)
    image=models.ImageField(upload_to="media/pimg")
    name=models.CharField(max_length=200)
    price=models.IntegerField()
    Availability=models.CharField(choices=Availability,null=True,max_length=100)
    date=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class UserCreateFrom(UserCreationForm):
    email=forms.EmailField(required=True,label='Email',error_messages={'exist':'This is already exist'})
    class Meta:
        model=User
        fields=('username','email','password1','password2')

    def __init__(self,*args,**kwargs):
        super(UserCreateFrom,self).__init__(*args,**kwargs)
        self.fields['username'].widget.attrs['placeholder']='Enter Username'
        self.fields['email'].widget.attrs['placeholder'] = 'Enter Email'
        self.fields['password1'].widget.attrs['placeholder'] = 'Enter Password'
        self.fields['password2'].widget.attrs['placeholder'] = 'Enter Confirm Password'

    def save(self,commit=True):
        user=super(UserCreateFrom,self).save(commit=False)
        user.email=self.cleaned_data['email']

        if commit:
            user.save()
        return user
    def clean_email(self):
        if User.objects.filter(email=self.cleaned_data['email']).exists():
            raise forms.ValidationError(self.fields['email'].error_messages['exist'])

        return self.cleaned_data['email']

class Order(models.Model):
    image=models.ImageField(upload_to='media/order/image')
    product=models.CharField(max_length=1000)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    quantity=models.CharField(max_length=1000)
    price=models.IntegerField()
    address=models.TextField()
    phone=models.CharField(max_length=13)
    pincode=models.CharField(max_length=6)
    date=models.DateField(default=datetime.datetime.today)
    total=models.CharField(max_length=10000)

    def __str__(self):
        return self.product


class Contactus(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    subject=models.CharField(max_length=100)
    message=models.TextField()

    def __str__(self):
        return self.name
