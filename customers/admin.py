from django.contrib import admin
from customers.models import Customer
from unfold.admin import ModelAdmin

@admin.register(Customer)
class CustomerAdmin(ModelAdmin):
    pass

