# 部署变更日志

## 新增文件（可删除）
- `deploy/` 整个目录 — 部署配置，不影响运行
- `staticfiles/` — collectstatic 生成，可删除

## 修改文件（需要回滚）

### farm_products/settings.py
原值备份：
- `DEBUG = True` → `DEBUG = os.environ.get('DEBUG', 'True') == 'True'`
- `SECRET_KEY = 'django-insecure-5tdz47...'` → `SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-5tdz47...')`
- `ALLOWED_HOSTS = []` → `ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost').split(',')`
- 新增 `STATIC_ROOT = BASE_DIR / 'staticfiles'`（collectstatic 用）
- 新增 `import os`

回滚方法：改回上面的原值，删除 STATIC_ROOT 行和 import os
