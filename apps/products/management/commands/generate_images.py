# -*- coding: utf-8 -*-
"""生成高质量产品卡片图片: python manage.py generate_images"""
import sys, io, os, math
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from apps.products.models import Product
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from io import BytesIO


class Command(BaseCommand):
    help = '生成精美产品卡片图片'

    GRADIENTS = [
        ('#FF6B35', '#F7931E'), ('#FF512F', '#DD2476'), ('#11998E', '#38EF7D'),
        ('#FC5C7D', '#6A82FB'), ('#FFD700', '#FF8C00'), ('#00B4DB', '#0083B0'),
        ('#E55D87', '#5FC3E4'), ('#FFA17F', '#00223E'), ('#C33764', '#1D2671'),
        ('#43C6AC', '#191654'), ('#F09819', '#EDDE5D'), ('#4CB8C4', '#3CD3AD'),
        ('#FF4B2B', '#FF416C'), ('#667EEA', '#764BA2'), ('#F2709C', '#FF9472'),
        ('#16A085', '#F4D03F'), ('#FC466B', '#3F5EFB'), ('#2193B0', '#6DD5ED'),
        ('#F12711', '#F5AF19'), ('#D31027', '#EA384D'), ('#7F00FF', '#E100FF'),
        ('#B2FEFA', '#0ED2F7'), ('#F857A6', '#FF5858'), ('#FF5F6D', '#FFC371'),
        ('#3A1C71', '#D76D77'), ('#11998E', '#38EF7D'), ('#00C9FF', '#92FE9D'),
        ('#FC354C', '#0ABFBC'), ('#EB5757', '#000000'), ('#BA8B02', '#181818'),
    ]

    EMOJIS = {
        '橙': '\U0001f34a', '桔': '\U0001f34a', '茶': '\U0001f375', '米': '\U0001f33e',
        '蟹': '\U0001f980', '莲': '\U0001fab7', '鸭': '\U0001f986', '鸡': '\U0001f413',
        '苹果': '\U0001f34e', '龙井': '\U0001f375', '葡萄': '\U0001f347', '皇菊': '\U0001f33c',
        '铁观音': '\U0001f375', '荔枝': '\U0001f34b', '豆豉': '\U0001fad8', '豆瓣': '\U0001fad8',
        '普洱': '\U0001f375', '樱桃': '\U0001f352', '山药': '\U0001f955', '芒果': '\U0001f34b',
        '枣': '\U0001f34e', '参': '\U0001f990', '蜂蜜': '\U0001f36f', '竹笋': '\U0001f331',
        '石鸡': '\U0001f357', '蜜桔': '\U0001f34a', '脐橙': '\U0001f34a',
    }

    def get_emoji(self, name):
        for k, v in self.EMOJIS.items():
            if k in name:
                return v
        return '\U0001f33e'

    def handle(self, *args, **kwargs):
        products = list(Product.objects.all())
        count = 0

        for i, product in enumerate(products):
            g1, g2 = self.GRADIENTS[i % len(self.GRADIENTS)]
            img_bytes = self.make_image(product.name, g1, g2, self.get_emoji(product.name))
            filename = f'product_{product.id}.jpg'
            product.image.save(filename, ContentFile(img_bytes), save=True)
            count += 1
            self.stdout.write(f'  OK  {product.name}')

        self.stdout.write(self.style.SUCCESS(f'\nDone: {count} images'))

    def make_image(self, name, c1, c2, emoji):
        w, h = 420, 420
        img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # 渐变背景
        for y in range(h):
            r = int(int(c1[1:3], 16) + (int(c2[1:3], 16) - int(c1[1:3], 16)) * y / h)
            g = int(int(c1[3:5], 16) + (int(c2[3:5], 16) - int(c1[3:5], 16)) * y / h)
            b = int(int(c1[5:7], 16) + (int(c2[5:7], 16) - int(c1[5:7], 16)) * y / h)
            draw.line([(0, y), (w, y)], fill=(r, g, b))

        # 装饰圆形
        draw.ellipse([w-120, -40, w+60, 140], fill=(255, 255, 255, 30))
        draw.ellipse([-50, h-100, 100, h+50], fill=(255, 255, 255, 20))

        # 居中大 emoji
        try:
            font_emoji = ImageFont.truetype('C:/Windows/Fonts/seguiemj.ttf', 100)
        except:
            font_emoji = ImageFont.load_default()
        bbox = draw.textbbox((0, 0), emoji, font=font_emoji)
        ex = (w - bbox[2] + bbox[0]) // 2
        ey = (h - bbox[3] + bbox[1]) // 2 - 30
        draw.text((ex, ey), emoji, fill=(255, 255, 255, 220), font=font_emoji, embedded_color=True)

        # 产品名称 - 底部白色半透明横条
        draw.rectangle([0, h-90, w, h], fill=(0, 0, 0, 100))
        try:
            font_name = ImageFont.truetype('C:/Windows/Fonts/msyhbd.ttf', 30)
        except:
            try:
                font_name = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 28)
            except:
                font_name = ImageFont.load_default()

        bbox = draw.textbbox((0, 0), name, font=font_name)
        nx = (w - bbox[2] + bbox[0]) // 2
        draw.text((nx, h-70), name, fill=(255, 255, 255), font=font_name)

        # 副标签
        try:
            font_tag = ImageFont.truetype('C:/Windows/Fonts/msyh.ttc', 14)
        except:
            font_tag = font_name
        draw.text((18, h-25), '农产品信息管理平台', fill=(255, 255, 255, 180), font=font_tag)

        # 保存
        rgb = Image.new('RGB', (w, h), (255, 255, 255))
        rgb.paste(img, (0, 0), img)
        buf = BytesIO()
        rgb.save(buf, format='JPEG', quality=92)
        return buf.getvalue()
