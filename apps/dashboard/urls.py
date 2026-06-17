from django.urls import path
from . import views, chat_api

urlpatterns = [
    path('api/chat/', chat_api.chat_api, name='chat_api'),
    path('admin/dashboard/', views.dashboard_view, name='admin_dashboard'),
    path('admin/dashboard/api/category-pie', views.api_category_pie, name='api_category_pie'),
    path('admin/dashboard/api/sales-ranking', views.api_sales_ranking, name='api_sales_ranking'),
    path('admin/dashboard/api/price-trend', views.api_price_trend, name='api_price_trend'),
    path('admin/dashboard/api/origin-distribution', views.api_origin_distribution, name='api_origin_distribution'),
    path('admin/dashboard/api/monthly-sales', views.api_monthly_sales, name='api_monthly_sales'),
    path('admin/dashboard/api/china-map', views.api_china_map, name='api_china_map'),
    path('admin/dashboard/api/price-predict', views.api_price_predict, name='api_price_predict'),
]
