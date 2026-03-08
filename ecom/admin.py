from django.contrib import admin
from .models import Category,Sub_Category,Product,Order,Contactus,Brand

# Register your models here.
admin.site.register(Category)
admin.site.register(Sub_Category)
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(Contactus)
admin.site.register(Brand)