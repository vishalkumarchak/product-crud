from django.urls import path
from .views import *

urlpatterns = [

    path('', admin_login, name='login'),

    path('dashboard/', dashboard, name='dashboard'),

    path('add-product/', add_product, name='add_product'),

    path('products/', products, name='products'),

    path('update-product/<int:id>/', update_product, name='update_product'),

    path('delete-product/<int:id>/', delete_product, name='delete_product')
]