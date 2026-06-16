from django.db import models


class Category(models.Model):
    STATUS_CHOICES = [('active', '启用'), ('disabled', '停用')]
    name = models.CharField('分类名称', max_length=50, unique=True)
    description = models.TextField('分类描述', blank=True)
    status = models.CharField('状态', max_length=10, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        db_table = 'categories'
        verbose_name = '分类'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Origin(models.Model):
    province = models.CharField('省份', max_length=30)
    city = models.CharField('城市', max_length=30)
    district = models.CharField('地区名称', max_length=50)
    specialty = models.CharField('特色农产品', max_length=200, blank=True)
    description = models.TextField('产地介绍', blank=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        db_table = 'origins'
        verbose_name = '产地'
        verbose_name_plural = verbose_name
        ordering = ['province', 'city']
        unique_together = ['province', 'city', 'district']

    def __str__(self):
        return f'{self.province} {self.city} {self.district}'


class Product(models.Model):
    UNIT_CHOICES = [
        ('斤', '斤'), ('箱', '箱'), ('袋', '袋'), ('个', '个'),
        ('公斤', '公斤'), ('瓶', '瓶'), ('罐', '罐'), ('包', '包'),
    ]

    name = models.CharField('农产品名称', max_length=100)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='所属分类',
                                  related_name='products', db_column='category_id')
    origin = models.ForeignKey(Origin, on_delete=models.PROTECT, verbose_name='产地',
                                related_name='products', db_column='origin_id')
    retail_price = models.DecimalField('零售价格', max_digits=10, decimal_places=2)
    stock = models.IntegerField('库存数量', default=0)
    unit = models.CharField('计量单位', max_length=20, choices=UNIT_CHOICES, default='斤')
    image = models.ImageField('产品图片', upload_to='uploads/%Y/%m/', blank=True)
    description = models.TextField('产品描述', blank=True)
    is_listed = models.BooleanField('上架状态', default=True)
    created_at = models.DateTimeField('创建时间', auto_now_add=True)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    class Meta:
        db_table = 'products'
        verbose_name = '农产品'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return self.name
