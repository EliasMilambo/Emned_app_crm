from django.urls import path
from customers.views import index, create_customer, read_customer, update_customer, delete_customer, search_customer

urlpatterns = [
    path('', index, name='index'),
    path('create/', create_customer, name='create_customer'),
    path('read/<int:pk>/', read_customer, name='read_customer'),
    path('update/<int:pk>/', update_customer, name='update_customer'),
    path('delete/<int:pk>/', delete_customer, name='delete_customer'),
    path('search/', search_customer, name='search_customer'),
]