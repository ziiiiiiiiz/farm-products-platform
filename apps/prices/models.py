from django.db import models

class Price(models.Model):
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE,
                                 verbose_name='农产品', related_name='prices', db_column='product_id')
    record_date = models.DateField('记录日期')
    market_price = models.DecimalField('市场价格', max_digits=10, decimal_places=2, null=True, blank=True)
    wholesale_price = models.DecimalField('批发价格', max_digits=10, decimal_places=2, null=True, blank=True)
    retail_price = models.DecimalField('零售价格', max_digits=10, decimal_places=2, null=True, blank=True)
    remark = models.TextField('备注', blank=True)
    created_at = models.DateTimeField('录入时间', auto_now_add=True)

    class Meta:
        db_table = 'prices'
        verbose_name = '价格数据'
        verbose_name_plural = verbose_name
        ordering = ['-record_date']
        unique_together = ['product', 'record_date']

    def __str__(self):
        return f'{self.product.name} {self.record_date}'
