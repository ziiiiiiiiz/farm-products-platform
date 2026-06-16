from django.urls import path
from . import views

urlpatterns = [
    path('admin/prices/', views.price_list, name='admin_prices'),
    path('admin/prices/create/', views.price_create, name='price_create'),
    path('admin/prices/<int:pk>/delete/', views.price_delete, name='price_delete'),
]
