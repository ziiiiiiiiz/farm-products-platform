from django.urls import path
from . import views

urlpatterns = [
    # 购物车
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/update/<int:cart_id>/', views.cart_update, name='cart_update'),
    path('cart/remove/<int:cart_id>/', views.cart_remove, name='cart_remove'),
    # 用户订单
    path('orders/', views.order_list, name='order_list'),
    path('orders/create/', views.order_create, name='order_create'),
    path('orders/<int:pk>/', views.order_detail, name='order_detail'),
    # 管理员订单
    path('admin/orders/', views.admin_order_list, name='admin_orders'),
    path('admin/orders/<int:pk>/status/', views.admin_order_status, name='admin_order_status'),
]
