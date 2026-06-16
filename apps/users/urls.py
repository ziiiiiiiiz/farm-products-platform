from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('admin/', views.admin_index, name='admin_index'),
    path('admin/users/', views.user_list_view, name='admin_users'),
    path('admin/users/<int:user_id>/toggle/', views.user_toggle_status, name='user_toggle'),
    path('admin/users/<int:user_id>/delete/', views.user_delete, name='user_delete'),
]
