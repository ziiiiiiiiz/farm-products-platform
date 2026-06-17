from django.db.models import Count, Sum
from django.db.models.functions import ExtractMonth, ExtractYear
from apps.products.models import Product, Category, Origin
from apps.orders.models import Order, OrderItem
from apps.prices.models import Price
from collections import defaultdict


def get_category_pie():
    data = Category.objects.filter(status='active').annotate(count=Count('products'))
    return [{'name': c.name, 'value': c.count} for c in data if c.count > 0]


def get_sales_ranking():
    data = OrderItem.objects.values('product__name').annotate(
        total_qty=Sum('quantity')
    ).order_by('-total_qty')[:10]
    return [{'name': d['product__name'], 'value': d['total_qty']} for d in data]


def get_price_trend(product_id):
    prices = Price.objects.filter(product_id=product_id).order_by('record_date')[:12]
    dates = [p.record_date.strftime('%Y-%m') for p in prices]
    retail = [float(p.retail_price) if p.retail_price else None for p in prices]
    market = [float(p.market_price) if p.market_price else None for p in prices]
    wholesale = [float(p.wholesale_price) if p.wholesale_price else None for p in prices]
    return {'dates': dates, 'retail': retail, 'market': market, 'wholesale': wholesale}


def get_origin_distribution():
    data = Origin.objects.annotate(count=Count('products'))
    return [{'name': f'{o.province} {o.district}', 'value': o.count} for o in data if o.count > 0]


def get_monthly_sales():
    orders = Order.objects.filter(
        status__in=['paid', 'shipping', 'shipped', 'completed']
    ).values('id', 'total_amount', 'created_at').order_by('created_at')

    monthly = defaultdict(float)
    for o in orders:
        if o['created_at']:
            key = o['created_at'].strftime('%Y-%m')
            monthly[key] += float(o['total_amount'])

    return [{'month': k, 'value': round(v, 2)} for k, v in sorted(monthly.items())]


def get_china_map():
    data = Origin.objects.values('province').annotate(count=Count('products'))
    return [{'name': d['province'], 'value': d['count']} for d in data]
