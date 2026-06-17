from django.db import models
from django.conf import settings
from django.utils import timezone

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', '待支付'),
        ('paid', '已支付'),
        ('shipping', '待发货'),
        ('shipped', '已发货'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                              verbose_name='用户', related_name='orders', db_column='user_id')
    total_amount = models.DecimalField('订单总金额', max_digits=10, decimal_places=2)
    status = models.CharField('订单状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    address = models.TextField('收货地址', blank=True)
    created_at = models.DateTimeField('下单时间', default=timezone.now)
    paid_at = models.DateTimeField('支付时间', null=True, blank=True)
    shipped_at = models.DateTimeField('发货时间', null=True, blank=True)
    completed_at = models.DateTimeField('完成时间', null=True, blank=True)

    class Meta:
        db_table = 'orders'
        verbose_name = '订单'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return f'订单 #{self.id} - {self.user.username}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='订单',
                               related_name='items', db_column='order_id')
    product = models.ForeignKey('products.Product', on_delete=models.PROTECT,
                                 verbose_name='农产品', db_column='product_id')
    quantity = models.IntegerField('购买数量')
    unit_price = models.DecimalField('下单时单价', max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'order_items'
        verbose_name = '订单明细'
        verbose_name_plural = verbose_name

    def subtotal(self):
        return self.unit_price * self.quantity


class CartItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                              verbose_name='用户', related_name='cart_items', db_column='user_id')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE,
                                 verbose_name='农产品', db_column='product_id')
    quantity = models.IntegerField('数量', default=1)

    class Meta:
        db_table = 'cart_items'
        verbose_name = '购物车'
        verbose_name_plural = verbose_name
        unique_together = ['user', 'product']

    def __str__(self):
        return f'{self.user.username} 购物车: {self.product.name} x{self.quantity}'
