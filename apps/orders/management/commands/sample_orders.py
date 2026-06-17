# -*- coding: utf-8 -*-
"""生成测试订单数据: python manage.py sample_orders"""
import sys, io, random
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from apps.users.models import User
from apps.products.models import Product
from apps.orders.models import Order, OrderItem


class Command(BaseCommand):
    help = '生成 20 条测试订单用于图表展示'

    def handle(self, *args, **kwargs):
        user = User.objects.filter(role='user').first()
        if not user:
            self.stdout.write('  跳过: 无普通用户')
            return

        # 清除旧订单
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        self.stdout.write('  已清除旧订单数据')

        products = list(Product.objects.filter(is_listed=True))
        random.seed(7)

        count = 0
        for i in range(50):
            product = random.choice(products)
            qty = random.randint(1, 5)
            price = float(product.retail_price)
            total = round(price * qty, 2)

            # 均匀分布到过去12个月
            month_offset = i % 12  # 0-11个月前
            days_ago = month_offset * 30 + random.randint(0, 27)
            order_date = timezone.now() - timedelta(days=days_ago)

            status = random.choice(['paid', 'paid', 'shipping', 'shipped', 'shipped', 'completed'])

            order = Order.objects.create(
                user=user,
                total_amount=total,
                status=status,
                address='测试地址 南昌市青山湖区',
                created_at=order_date,
                paid_at=order_date + timedelta(hours=1) if status != 'pending' else None,
                shipped_at=order_date + timedelta(days=1) if status in ('shipped', 'completed') else None,
                completed_at=order_date + timedelta(days=3) if status == 'completed' else None,
            )

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                unit_price=price,
            )

            count += 1
            self.stdout.write(f'  ✓ #{order.id} {product.name} x{qty} ¥{total} [{status}]')

        self.stdout.write(self.style.SUCCESS(f'\n✔ {count} 条测试订单已生成'))
