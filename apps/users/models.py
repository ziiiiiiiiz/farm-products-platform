from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', '管理员'),
        ('user', '普通用户'),
    ]
    STATUS_CHOICES = [
        ('active', '正常'),
        ('disabled', '禁用'),
    ]

    real_name = models.CharField('真实姓名', max_length=50, blank=True)
    phone = models.CharField('手机号', max_length=20, blank=True)
    role = models.CharField('角色', max_length=10, choices=ROLE_CHOICES, default='user')
    status = models.CharField('状态', max_length=10, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField('注册时间', auto_now_add=True)

    class Meta:
        db_table = 'users'
        verbose_name = '用户'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.username
