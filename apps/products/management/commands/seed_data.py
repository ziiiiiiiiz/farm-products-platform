# -*- coding: utf-8 -*-
"""种子数据管理命令：python manage.py seed_data"""
from django.core.management.base import BaseCommand
from apps.users.models import User
from apps.products.models import Category, Origin, Product
from apps.prices.models import Price
from datetime import date
import random


class Command(BaseCommand):
    help = '导入种子数据'

    def handle(self, *args, **kwargs):
        import sys
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        random.seed(42)

        # 1. 管理员
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@farm.com', 'admin123',
                                          role='admin', real_name='系统管理员')
            self.stdout.write(self.style.SUCCESS('✓ 管理员: admin / admin123'))

        # 2. 测试用户
        if not User.objects.filter(username='testuser').exists():
            User.objects.create_user('testuser', email='test@farm.com', password='test123',
                                     role='user', real_name='测试用户', phone='13800000000')
            self.stdout.write(self.style.SUCCESS('✓ 测试用户: testuser / test123'))

        # 3. 8 个分类
        cat_names = ['水果类', '蔬菜类', '粮油类',
                     '水产类', '畜禽类', '茶叶类',
                     '干货类', '其他']
        cat_objs = {}
        for name in cat_names:
            desc = f'{name}农产品'
            obj, _ = Category.objects.get_or_create(name=name, defaults={'description': desc})
            cat_objs[name] = obj
        self.stdout.write(self.style.SUCCESS(f'✓ 分类: {len(cat_objs)} 个'))

        # 4. 10 个产地
        origins_data = [
            ('江西省', '赣州市', '信丰县', '赣南脐橙'),
            ('江西省', '上饶市', '婺源县', '婺源绿茶'),
            ('江西省', '九江市', '庐山市', '庐山云雾茶'),
            ('江西省', '南昌市', '进贤县', '军山湖大闸蟹'),
            ('江西省', '吉安市', '井冈山市', '井冈山红米'),
            ('江西省', '吉安市', '遂川县', '遂川板鸭'),
            ('江西省', '吉安市', '泰和县', '泰和乌鸡'),
            ('山东省', '烟台市', '蓬莱区', '烟台苹果'),
            ('浙江省', '杭州市', '西湖区', '西湖龙井'),
            ('新疆', '吐鲁番市', '高昌区', '吐鲁番葡萄'),
        ]
        origin_objs = {}
        for prov, city, dist, spec in origins_data:
            desc_text = f'{prov}{city}{dist}，以{spec}闻名。'
            obj, _ = Origin.objects.get_or_create(
                province=prov, city=city, district=dist,
                defaults={'specialty': spec, 'description': desc_text}
            )
            origin_objs[f'{prov}-{dist}'] = obj
        self.stdout.write(self.style.SUCCESS(f'✓ 产地: {len(origin_objs)} 个'))

        # 5. 15 个农产品
        products_data = [
            ('赣南脐橙', '水果类', '江西省-信丰县', 8.5, 500, '斤'),
            ('南丰蜜桔', '水果类', '江西省-婺源县', 6.0, 400, '斤'),
            ('婺源绿茶', '茶叶类', '江西省-婺源县', 128.0, 100, '罐'),
            ('鄱阳湖大米', '粮油类', '江西省-婺源县', 45.0, 300, '袋'),
            ('井冈山红米', '粮油类', '江西省-井冈山市', 25.0, 200, '袋'),
            ('庐山云雾茶', '茶叶类', '江西省-庐山市', 198.0, 80, '罐'),
            ('军山湖大闸蟹', '水产类', '江西省-进贤县', 168.0, 50, '斤'),
            ('广昌白莲', '干货类', '江西省-进贤县', 55.0, 150, '袋'),
            ('遂川板鸭', '畜禽类', '江西省-遂川县', 68.0, 120, '只'),
            ('泰和乌鸡', '畜禽类', '江西省-泰和县', 88.0, 80, '只'),
            ('烟台苹果', '水果类', '山东省-蓬莱区', 7.5, 600, '斤'),
            ('西湖龙井', '茶叶类', '浙江省-西湖区', 299.0, 60, '罐'),
            ('吐鲁番葡萄', '水果类', '新疆-高昌区', 12.0, 350, '斤'),
            ('庐山石鸡', '畜禽类', '江西省-庐山市', 98.0, 40, '斤'),
            ('婺源皇菊', '茶叶类', '江西省-婺源县', 88.0, 90, '罐'),
        ]
        product_objs = []
        for name, cat, orig_key, price, stock, unit in products_data:
            origin_obj = origin_objs[orig_key]
            desc_text = f'{name}，产自{origin_obj.province}{origin_obj.city}{origin_obj.district}，品质优良。'
            obj, _ = Product.objects.get_or_create(name=name, defaults={
                'category': cat_objs[cat],
                'origin': origin_obj,
                'retail_price': price,
                'stock': stock,
                'unit': unit,
                'is_listed': True,
                'description': desc_text,
            })
            product_objs.append(obj)
        self.stdout.write(self.style.SUCCESS(f'✓ 农产品: {len(product_objs)} 个'))

        # 6. 12 个月价格记录
        count = 0
        for product in product_objs:
            base_price = float(product.retail_price)
            for month_offset in range(12):
                y = 2025 + ((7 + month_offset - 1) // 12)
                m = ((7 + month_offset - 1) % 12) + 1
                record_date = date(y, m, 1)
                market = round(base_price * random.uniform(0.70, 0.95), 2)
                wholesale = round(base_price * random.uniform(0.80, 0.98), 2)
                retail = round(base_price * random.uniform(0.90, 1.10), 2)
                _, created = Price.objects.get_or_create(
                    product=product, record_date=record_date,
                    defaults={
                        'market_price': market,
                        'wholesale_price': wholesale,
                        'retail_price': retail,
                        'remark': '自动生成模拟数据'
                    }
                )
                if created:
                    count += 1
        self.stdout.write(self.style.SUCCESS(
            f'✓ 价格记录: {count} 条 ({len(product_objs)} 种 x 12 月)'
        ))

        self.stdout.write(self.style.SUCCESS('\n=== 种子数据导入完成! ==='))
