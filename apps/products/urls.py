from django.urls import path
from . import views

urlpatterns = [
    # 前台
    path('', views.home, name='home'),
    path('products/<int:pk>/', views.product_detail, name='product_detail'),
    # 后台-分类
    path('admin/categories/', views.category_list, name='admin_categories'),
    path('admin/categories/create/', views.category_create, name='category_create'),
    path('admin/categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('admin/categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('admin/categories/<int:pk>/toggle/', views.category_toggle, name='category_toggle'),
    # 后台-产地
    path('admin/origins/', views.origin_list, name='admin_origins'),
    path('admin/origins/create/', views.origin_create, name='origin_create'),
    path('admin/origins/<int:pk>/edit/', views.origin_edit, name='origin_edit'),
    path('admin/origins/<int:pk>/delete/', views.origin_delete, name='origin_delete'),
    # 后台-农产品
    path('admin/products/', views.product_list, name='admin_products'),
    path('admin/products/create/', views.product_create, name='product_create'),
    path('admin/products/<int:pk>/edit/', views.product_edit, name='product_edit'),
    path('admin/products/<int:pk>/delete/', views.product_delete, name='product_delete'),
    path('admin/products/<int:pk>/toggle/', views.product_toggle, name='product_toggle'),
]
