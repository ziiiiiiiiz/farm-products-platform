#!/bin/bash
# 农产品平台部署脚本 - 在你的 Ubuntu 服务器上执行
# 用法: chmod +x deploy.sh && sudo bash deploy.sh

set -e

PROJECT_DIR="/var/www/farm"
DOMAIN="farm.ziiiii.xyz"  # ← 改成你的实际子域名

echo "=== 1. 安装依赖 ==="
apt update
apt install -y python3 python3-pip python3-venv nginx

echo "=== 2. 创建目录 ==="
mkdir -p $PROJECT_DIR
mkdir -p /var/log

echo "=== 3. 创建 MySQL 数据库 ==="
mysql -u root -p123456 -e "CREATE DATABASE IF NOT EXISTS farm_products_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;" 2>/dev/null || {
    echo "密码不对？手动执行："
    echo "  mysql -u root -p -e \"CREATE DATABASE IF NOT EXISTS farm_products_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;\""
}

echo "=== 4. 创建虚拟环境 ==="
python3 -m venv $PROJECT_DIR/venv
source $PROJECT_DIR/venv/bin/activate
pip install django==4.2 mysqlclient pillow scikit-learn numpy gunicorn

echo "=== 5. 配置 settings.py ==="
# 确保 DEBUG=False 和 ALLOWED_HOSTS 正确
sed -i "s/DEBUG = True/DEBUG = False/" $PROJECT_DIR/farm_products/settings.py
sed -i "s/ALLOWED_HOSTS = \[\]/ALLOWED_HOSTS = ['$DOMAIN', 'localhost']/" $PROJECT_DIR/farm_products/settings.py

echo "=== 6. 迁移数据库 ==="
python $PROJECT_DIR/manage.py migrate
python $PROJECT_DIR/manage.py collectstatic --noinput

echo "=== 7. 导入种子数据 ==="
PYTHONIOENCODING=utf-8 python $PROJECT_DIR/manage.py seed_data

echo "=== 8. 配置 systemd ==="
cp $PROJECT_DIR/deploy/gunicorn.service /etc/systemd/system/farm.service
systemctl daemon-reload
systemctl enable --now farm

echo "=== 9. 配置 Nginx ==="
cp $PROJECT_DIR/deploy/nginx-farm.conf /etc/nginx/sites-available/farm
sed -i "s/farm.ziiiii.xyz/$DOMAIN/" /etc/nginx/sites-available/farm
ln -sf /etc/nginx/sites-available/farm /etc/nginx/sites-enabled/
nginx -t && systemctl reload nginx

echo "=== 部署完成! ==="
echo "访问: http://$DOMAIN"
echo "检查: systemctl status farm"
echo "日志: tail -f /var/log/farm-error.log"
