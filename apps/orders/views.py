from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from apps.users.decorators import admin_required
from apps.products.models import Product
from .models import CartItem, Order, OrderItem

# ===== 购物车 =====
@login_required
def cart_view(request):
    if request.user.role != 'user':
        return redirect('home')
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(item.product.retail_price * item.quantity for item in cart_items)
    return render(request, 'user/cart.html', {'cart_items': cart_items, 'total': total})

@login_required
def cart_add(request, product_id):
    if request.user.role != 'user':
        messages.warning(request, '仅普通用户可使用购物车。')
        return redirect('home')
    product = get_object_or_404(Product, id=product_id, is_listed=True)
    quantity = int(request.POST.get('quantity', 1))
    if quantity > product.stock:
        messages.warning(request, f'库存不足，当前库存 {product.stock} {product.unit}。')
        return redirect('product_detail', pk=product_id)

    cart_item, created = CartItem.objects.get_or_create(
        user=request.user, product=product,
        defaults={'quantity': quantity}
    )
    if not created:
        new_qty = cart_item.quantity + quantity
        if new_qty > product.stock:
            messages.warning(request, f'购物车已有 {cart_item.quantity}，总数量超过库存 ({product.stock})。')
            return redirect('product_detail', pk=product_id)
        cart_item.quantity = new_qty
        cart_item.save()
    messages.success(request, f'{product.name} x{quantity} 已加入购物车。')
    return redirect('cart')

@login_required
def cart_update(request, cart_id):
    item = get_object_or_404(CartItem, id=cart_id, user=request.user)
    if request.method == 'POST':
        qty = int(request.POST.get('quantity', 1))
        if qty > item.product.stock:
            messages.warning(request, '库存不足。')
        else:
            item.quantity = qty
            item.save()
    return redirect('cart')

@login_required
def cart_remove(request, cart_id):
    item = get_object_or_404(CartItem, id=cart_id, user=request.user)
    item.delete()
    messages.success(request, f'{item.product.name} 已从购物车移除。')
    return redirect('cart')

# ===== 用户订单 =====
@login_required
def order_create(request):
    if request.user.role != 'user':
        return redirect('home')
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    if not cart_items:
        messages.warning(request, '购物车为空。')
        return redirect('cart')
    if request.method == 'POST':
        address = request.POST.get('address', '')
        if not address:
            messages.warning(request, '请填写收货地址。')
            return render(request, 'user/order_create.html', {'cart_items': cart_items})
        total = sum(item.product.retail_price * item.quantity for item in cart_items)
        order = Order.objects.create(user=request.user, total_amount=total, address=address)
        for item in cart_items:
            OrderItem.objects.create(
                order=order, product=item.product,
                quantity=item.quantity, unit_price=item.product.retail_price
            )
            item.product.stock -= item.quantity
            item.product.save()
        cart_items.delete()
        messages.success(request, f'订单 #{order.id} 已提交，请完成支付。')
        return redirect('order_detail', pk=order.id)
    return render(request, 'user/order_create.html', {'cart_items': cart_items})

@login_required
def order_list(request):
    if request.user.role == 'admin':
        return redirect('admin_orders')
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product')
    return render(request, 'user/order_list.html', {'orders': orders})

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order.objects.prefetch_related('items__product'), pk=pk)
    if request.user.role != 'admin' and order.user != request.user:
        return redirect('home')
    return render(request, 'user/order_detail.html', {'order': order})

# ===== 管理员订单管理 =====
@login_required
@admin_required
def admin_order_list(request):
    orders = Order.objects.select_related('user').prefetch_related('items__product').all()
    return render(request, 'admin/order_list.html', {'orders': orders})

@login_required
@admin_required
def admin_order_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    new_status = request.GET.get('status', '')
    valid_transitions = {
        'pending': ['paid', 'cancelled'],
        'paid': ['shipping', 'cancelled'],
        'shipping': ['shipped'],
        'shipped': ['completed'],
    }
    if new_status in valid_transitions.get(order.status, []):
        order.status = new_status
        now = timezone.now()
        if new_status == 'paid': order.paid_at = now
        elif new_status == 'shipped': order.shipped_at = now
        elif new_status == 'completed': order.completed_at = now
        order.save()
        messages.success(request, f'订单 #{order.id} 状态已更新为"{order.get_status_display()}"。')
    else:
        messages.warning(request, f'不允许从"{order.get_status_display()}"转换为"{new_status}"。')
    return redirect('admin_orders')
