# 农产品信息管理与数据可视化平台

基于 Django 的农产品信息管理与数据可视化全栈 Web 平台。实训项目，涵盖用户管理、农产品 CRUD、购物车与订单、价格管理、ECharts 数据可视化等完整功能。

## 技术栈

- **后端**: Django 4.x + Django ORM
- **数据库**: MySQL 8.x / SQLite
- **前端**: Bootstrap 5 + ECharts 5 + SweetAlert2
- **Python**: 3.10+

## 功能模块

| 模块 | 说明 |
|------|------|
| 用户登录与权限管理 | 注册/登录/退出，管理员与普通用户双角色 |
| 农产品分类管理 | 分类增删改查，启用/停用 |
| 农产品信息管理 | 产品 CRUD，图片上传，上架/下架 |
| 产地信息管理 | 省份/城市/地区三级管理 |
| 订单与销售管理 | 购物车，订单提交，状态流转 |
| 价格数据管理 | 市场价格/批发价/零售价录入与查询 |
| 数据统计与可视化 | 5 种 ECharts 图表 + 中国地图 + 价格预测 |

## 快速启动

### 1. 创建虚拟环境

```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# source venv/bin/activate    # Linux/Mac
pip install -r requirements.txt
```

### 2. 配置数据库

默认使用 SQLite（开箱即用）。如需 MySQL，修改 `farm_products/settings.py` 中的 `DATABASES` 配置。

### 3. 执行迁移

```bash
python manage.py migrate
```

### 4. 导入种子数据

```bash
python manage.py shell < fixtures/seed_data.py
```

### 5. 启动服务器

```bash
python manage.py runserver
```

### 6. 访问

- 前台首页: http://localhost:8000/
- 后台管理: http://localhost:8000/accounts/admin/
- 管理员账号: admin / admin123
- 测试用户: testuser / test123

## 项目结构

```
farm_products/                # Django 项目配置
apps/
├── users/                    # 用户认证与权限
├── products/                 # 分类、农产品、产地
├── orders/                   # 购物车与订单
├── prices/                   # 价格数据与预测
└── dashboard/                # 统计 API 与数据可视化
static/                       # CSS/JS/图片
templates/                    # Django 模板
├── admin/                    # 后台模板
├── user/                     # 前台模板
└── registration/             # 登录注册
```
