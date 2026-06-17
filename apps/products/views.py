from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from apps.users.decorators import admin_required
from .models import Category, Product, Origin
from .forms import CategoryForm, OriginForm, ProductForm


# ===== 前台视图 =====
def home(request):
    products = Product.objects.filter(is_listed=True).select_related('category', 'origin')
    q = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    if q:
        products = products.filter(name__icontains=q) | products.filter(description__icontains=q)
    if category_id:
        products = products.filter(category_id=category_id)
    products = products.distinct()

    # 排序
    sort = request.GET.get('sort', '')
    if sort == 'price_asc':
        products = products.order_by('retail_price')
    elif sort == 'price_desc':
        products = products.order_by('-retail_price')
    elif sort == 'newest':
        products = products.order_by('-created_at')

    # 分页：每页12个（4行x3列）
    paginator = Paginator(products, 12)
    page = request.GET.get('page', 1)
    try:
        products_page = paginator.page(page)
    except (PageNotAnInteger, EmptyPage):
        products_page = paginator.page(1)

    categories = Category.objects.filter(status='active')
    return render(request, 'user/product_list.html', {
        'products': products_page,
        'total_count': paginator.count,
        'q': q, 'categories': categories,
        'selected_category': int(category_id) if category_id else None,
    })


def product_detail(request, pk):
    product = get_object_or_404(
        Product.objects.filter(is_listed=True).select_related('category', 'origin'),
        pk=pk)
    return render(request, 'user/product_detail.html', {'product': product})


# ===== 分类管理 =====
@login_required
@admin_required
def category_list(request):
    categories = Category.objects.all()
    q = request.GET.get('q', '')
    if q:
        categories = categories.filter(name__icontains=q)
    return render(request, 'admin/category_list.html', {'categories': categories, 'q': q})


@login_required
@admin_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '分类添加成功。')
            return redirect('admin_categories')
    return redirect('admin_categories')


@login_required
@admin_required
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, '分类修改成功。')
            return redirect('admin_categories')
    return redirect('admin_categories')


@login_required
@admin_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if category.products.exists():
        messages.warning(request, f'分类"{category.name}"下仍有农产品，请先处理关联数据。')
    else:
        name = category.name
        category.delete()
        messages.success(request, f'分类"{name}"已删除。')
    return redirect('admin_categories')


@login_required
@admin_required
def category_toggle(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.status = 'disabled' if category.status == 'active' else 'active'
    category.save()
    messages.success(request, f'分类"{category.name}"已{category.get_status_display()}。')
    return redirect('admin_categories')


# ===== 产地管理 =====
@login_required
@admin_required
def origin_list(request):
    origins = Origin.objects.all()
    q = request.GET.get('q', '')
    if q:
        origins = origins.filter(
            province__icontains=q) | origins.filter(
            city__icontains=q) | origins.filter(district__icontains=q)
    return render(request, 'admin/origin_list.html', {'origins': origins.distinct(), 'q': q})


@login_required
@admin_required
def origin_create(request):
    if request.method == 'POST':
        form = OriginForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '产地添加成功。')
            return redirect('admin_origins')
    return redirect('admin_origins')


@login_required
@admin_required
def origin_edit(request, pk):
    origin = get_object_or_404(Origin, pk=pk)
    if request.method == 'POST':
        form = OriginForm(request.POST, instance=origin)
        if form.is_valid():
            form.save()
            messages.success(request, '产地修改成功。')
            return redirect('admin_origins')
    return redirect('admin_origins')


@login_required
@admin_required
def origin_delete(request, pk):
    origin = get_object_or_404(Origin, pk=pk)
    if origin.products.exists():
        messages.warning(request, f'产地"{origin.district}"下仍有农产品，请先处理关联数据。')
    else:
        name = origin.district
        origin.delete()
        messages.success(request, f'产地"{name}"已删除。')
    return redirect('admin_origins')


# ===== 农产品管理 =====
@login_required
@admin_required
def product_list(request):
    products = Product.objects.select_related('category', 'origin').all()
    q = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    if q:
        products = products.filter(name__icontains=q)
    if category_id:
        products = products.filter(category_id=category_id)
    categories = Category.objects.filter(status='active')
    return render(request, 'admin/product_list.html', {
        'products': products, 'q': q, 'categories': categories,
        'selected_category': int(category_id) if category_id else None,
    })


@login_required
@admin_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '农产品添加成功。')
            return redirect('admin_products')
    else:
        form = ProductForm()
    return render(request, 'admin/product_form.html', {'form': form, 'is_edit': False})


@login_required
@admin_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, '农产品修改成功。')
            return redirect('admin_products')
    else:
        form = ProductForm(instance=product)
    return render(request, 'admin/product_form.html',
                  {'form': form, 'is_edit': True, 'product': product})


@login_required
@admin_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    name = product.name
    product.delete()
    messages.success(request, f'农产品"{name}"已删除。')
    return redirect('admin_products')


@login_required
@admin_required
def product_toggle(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.is_listed = not product.is_listed
    product.save()
    action = '上架' if product.is_listed else '下架'
    messages.success(request, f'"{product.name}"已{action}。')
    return redirect('admin_products')
