from django.http import JsonResponse
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.users.decorators import admin_required
from . import services
from apps.prices.services import predict_price


@login_required
@admin_required
def dashboard_view(request):
    return render(request, 'admin/dashboard.html')


@login_required
@admin_required
def api_category_pie(request):
    return JsonResponse({'data': services.get_category_pie()})


@login_required
@admin_required
def api_sales_ranking(request):
    return JsonResponse({'data': services.get_sales_ranking()})


@login_required
@admin_required
def api_price_trend(request):
    product_id = request.GET.get('product_id', 1)
    return JsonResponse({'data': services.get_price_trend(product_id)})


@login_required
@admin_required
def api_origin_distribution(request):
    return JsonResponse({'data': services.get_origin_distribution()})


@login_required
@admin_required
def api_monthly_sales(request):
    return JsonResponse({'data': services.get_monthly_sales()})


@login_required
@admin_required
def api_china_map(request):
    return JsonResponse({'data': services.get_china_map()})


@login_required
@admin_required
def api_price_predict(request):
    product_id = request.GET.get('product_id', 1)
    result = predict_price(product_id)
    return JsonResponse({'data': result})
