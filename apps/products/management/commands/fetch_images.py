# -*- coding: utf-8 -*-
"""icrawler Bing 图片搜索: python manage.py fetch_images"""
import sys, io, os, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from apps.products.models import Product
from icrawler.builtin import BingImageCrawler


class Command(BaseCommand):
    help = 'Bing 爬取产品对应真实图片'

    def handle(self, *args, **kwargs):
        products = list(Product.objects.all())
        download_dir = 'media/temp_fetch'
        os.makedirs(download_dir, exist_ok=True)

        got = 0
        for i, p in enumerate(products):
            self.stdout.write(f'[{i+1:2d}/30] {p.name} ... ', ending='')
            self.stdout.flush()

            # 清空临时目录
            for f in os.listdir(download_dir):
                os.remove(os.path.join(download_dir, f))

            try:
                crawler = BingImageCrawler(
                    downloader_threads=1,
                    storage={'root_dir': download_dir}
                )
                crawler.crawl(
                    keyword=p.name,
                    max_num=3,
                    min_size=(200, 200),
                    file_idx_offset=0
                )

                # 找下载的文件中最大的
                files = [f for f in os.listdir(download_dir) if f.endswith(('.jpg', '.jpeg', '.png', '.webp'))]
                if files:
                    best = max(files, key=lambda f: os.path.getsize(os.path.join(download_dir, f)))
                    path = os.path.join(download_dir, best)
                    with open(path, 'rb') as fh:
                        data = fh.read()
                    if len(data) > 3000:
                        if p.image:
                            try: p.image.delete(save=False)
                            except: pass
                        p.image.save(f'product_{p.id}.jpg', ContentFile(data), save=True)
                        got += 1
                        self.stdout.write(f'OK ({len(data)}B)')
                    else:
                        self.stdout.write('too small')
                else:
                    self.stdout.write('no file')
            except Exception as e:
                self.stdout.write(f'err: {e}')

            time.sleep(0.5)

        self.stdout.write(self.style.SUCCESS(f'\nDone: {got}/{len(products)}'))
