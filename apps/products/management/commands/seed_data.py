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

        # 4. 20 个产地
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
            ('福建省', '泉州市', '安溪县', '铁观音'),
            ('广东省', '广州市', '增城区', '增城荔枝'),
            ('湖南省', '长沙市', '浏阳市', '浏阳豆豉'),
            ('四川省', '成都市', '郫都区', '郫县豆瓣'),
            ('云南省', '普洱市', '思茅区', '普洱茶'),
            ('黑龙江省', '哈尔滨市', '五常市', '五常大米'),
            ('辽宁省', '大连市', '旅顺口区', '大连樱桃'),
            ('河南省', '焦作市', '温县', '铁棍山药'),
            ('陕西省', '延安市', '洛川县', '洛川苹果'),
            ('海南省', '三亚市', '天涯区', '海南芒果'),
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

        # 5. 30 个农产品
        products_data = [
            # 原15个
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
            # 新增15个
            ('安溪铁观音', '茶叶类', '福建省-安溪县', 158.0, 120, '罐'),
            ('增城荔枝', '水果类', '广东省-增城区', 25.0, 200, '斤'),
            ('浏阳豆豉', '干货类', '湖南省-浏阳市', 15.0, 300, '袋'),
            ('郫县豆瓣', '干货类', '四川省-郫都区', 18.0, 400, '瓶'),
            ('普洱茶', '茶叶类', '云南省-思茅区', 268.0, 70, '罐'),
            ('五常大米', '粮油类', '黑龙江省-五常市', 68.0, 500, '袋'),
            ('大连樱桃', '水果类', '辽宁省-旅顺口区', 45.0, 180, '斤'),
            ('铁棍山药', '蔬菜类', '河南省-温县', 12.0, 350, '斤'),
            ('洛川苹果', '水果类', '陕西省-洛川县', 9.9, 550, '斤'),
            ('海南芒果', '水果类', '海南省-天涯区', 15.0, 280, '斤'),
            ('新疆大枣', '干货类', '新疆-高昌区', 35.0, 400, '袋'),
            ('大连海参', '水产类', '辽宁省-旅顺口区', 388.0, 30, '斤'),
            ('烟台樱桃', '水果类', '山东省-蓬莱区', 38.0, 150, '斤'),
            ('婺源蜂蜜', '其他', '江西省-婺源县', 98.0, 100, '瓶'),
            ('井冈山竹笋', '蔬菜类', '江西省-井冈山市', 22.0, 200, '袋'),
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

        # 6. 18 个月价格记录（先清除旧数据）
        Price.objects.all().delete()
        count = 0
        for product in product_objs:
            base_price = float(product.retail_price)
            for month_offset in range(18):  # 18个月
                y = 2025 + ((7 + month_offset - 1) // 12)
                m = ((7 + month_offset - 1) % 12) + 1
                record_date = date(y, m, 1)
                # 带上涨趋势（18个月涨约10%）
                trend = 1.0 + (month_offset / 18.0) * 0.10
                market = round(base_price * trend * random.uniform(0.65, 0.85), 2)
                wholesale = round(base_price * trend * random.uniform(0.75, 0.90), 2)
                retail = round(base_price * trend * random.uniform(0.92, 1.08), 2)
                Price.objects.create(
                    product=product, record_date=record_date,
                    market_price=market,
                    wholesale_price=wholesale,
                    retail_price=retail,
                    remark='自动生成模拟数据'
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(
            f'✓ 价格记录: {count} 条 ({len(product_objs)} 种 x 12 月)'
        ))

        self.stdout.write(self.style.SUCCESS('\n=== 种子数据导入完成! ==='))
