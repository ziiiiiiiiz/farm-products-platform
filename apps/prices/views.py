from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.users.decorators import admin_required
from apps.products.models import Product
from .models import Price
from .forms import PriceForm

@login_required
@admin_required
def price_list(request):
    prices = Price.objects.select_related('product').all()
    product_id = request.GET.get('product', '')
    if product_id:
        prices = prices.filter(product_id=product_id)
    products = Product.objects.filter(is_listed=True)
    selected_product = int(product_id) if product_id else None
    return render(request, 'admin/price_list.html', {
        'prices': prices, 'products': products, 'selected_product': selected_product,
    })

@login_required
@admin_required
def price_create(request):
    if request.method == 'POST':
        form = PriceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '价格数据添加成功。')
            return redirect('admin_prices')
    return redirect('admin_prices')

@login_required
@admin_required
def price_delete(request, pk):
    price = get_object_or_404(Price, pk=pk)
    price.delete()
    messages.success(request, '价格记录已删除。')
    return redirect('admin_prices')
