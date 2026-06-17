"""
URL configuration for farm_products project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 自定义管理路由放在 Django Admin 前面，避免被 catch-all 拦截
    path('accounts/', include('apps.users.urls')),
    path('', include('apps.products.urls')),
    path('', include('apps.orders.urls')),
    path('', include('apps.prices.urls')),
    path('', include('apps.dashboard.urls')),
    # Django 内置 Admin 放最后
    path('admin/', admin.site.urls),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
