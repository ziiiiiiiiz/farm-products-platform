# 农产品信息管理与数据可视化平台 — 实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 构建一个基于 Django 的农产品信息管理与数据可视化全栈 Web 平台，含双角色（管理员/普通用户）、7 个功能模块、5 种 ECharts 图表 + 中国地图 + 购物车 + 价格预测。

**Architecture:** Django 模板全栈（前后端不分离），apps 按业务模块拆分（users/products/orders/prices/dashboard），Django ORM → MySQL 8.x，Bootstrap 5 + ECharts 5 前端。

**Tech Stack:** Django 4.x, MySQL 8.x, Bootstrap 5, ECharts 5, SweetAlert2, scikit-learn

---

## 文件结构映射

```
farm_products/
├── manage.py                                    # Django CLI 入口
├── farm_products/                               # 项目配置包
│   ├── __init__.py
│   ├── settings.py                              # MySQL/静态文件/媒体路径配置
│   ├── urls.py                                  # 根路由分发
│   └── wsgi.py                                  # WSGI 入口
├── apps/
│   ├── __init__.py
│   ├── users/                                   # App 1: 用户认证与权限
│   │   ├── __init__.py
│   │   ├── models.py                            # User 模型（继承 AbstractUser）
│   │   ├── views.py                             # 注册/登录/退出/用户管理
│   │   ├── urls.py                              # /accounts/* 路由
│   │   ├── forms.py                             # 注册/登录表单
│   │   └── decorators.py                        # @admin_required 装饰器
│   ├── products/                                # App 2: 分类+农产品+产地
│   │   ├── __init__.py
│   │   ├── models.py                            # Category, Product, Origin
│   │   ├── views.py                             # CRUD + 前台浏览/详情
│   │   ├── urls.py                              # /products/* + /admin/categories|products|origins/*
│   │   └── forms.py                             # Product/Category/Origin 表单
│   ├── orders/                                  # App 3: 购物车+订单
│   │   ├── __init__.py
│   │   ├── models.py                            # Order, OrderItem, CartItem
│   │   ├── views.py                             # 购物车增删改查 + 订单创建/状态管理
│   │   ├── urls.py                              # /cart/* + /orders/* + /admin/orders/*
│   │   └── forms.py                             # 订单确认表单
│   ├── prices/                                  # App 4: 价格数据
│   │   ├── __init__.py
│   │   ├── models.py                            # Price 模型
│   │   ├── views.py                             # 价格录入/查询/对比
│   │   ├── urls.py                              # /admin/prices/*
│   │   ├── forms.py                             # Price 表单
│   │   └── services.py                          # 线性回归价格预测
│   └── dashboard/                               # App 5: 数据统计与可视化
│       ├── __init__.py
│       ├── views.py                             # 统计 API + 看板页面
│       ├── urls.py                              # /admin/dashboard/*
│       └── services.py                          # 统计聚合逻辑
├── static/
│   ├── css/
│   │   └── style.css                            # 自定义样式（农业风主题）
│   ├── js/
│   │   ├── charts.js                            # 5 种图表 + 中国地图初始化
│   │   └── main.js                              # 通用交互（Toast/确认弹窗/图片预览）
│   ├── images/
│   └── china.json                               # ECharts 中国地图 GeoJSON
├── templates/
│   ├── base.html                                # 基础布局（导航栏+页脚+Toast）
│   ├── registration/
│   │   ├── login.html                           # 登录页
│   │   └── register.html                        # 注册页
│   ├── admin/                                   # 管理员后台模板
│   │   ├── base_admin.html                      # 后台布局（侧边栏+内容区）
│   │   ├── index.html                           # 管理首页
│   │   ├── user_list.html                       # 用户管理
│   │   ├── category_list.html                   # 分类管理
│   │   ├── product_list.html                    # 农产品管理
│   │   ├── product_form.html                    # 农产品新增/编辑
│   │   ├── origin_list.html                     # 产地管理
│   │   ├── order_list.html                      # 订单管理
│   │   ├── price_list.html                      # 价格管理
│   │   └── dashboard.html                       # 数据可视化看板
│   └── user/                                    # 普通用户前台模板
│       ├── product_list.html                    # 首页（产品浏览）
│       ├── product_detail.html                  # 产品详情
│       ├── cart.html                            # 购物车
│       ├── order_create.html                    # 订单确认
│       └── order_list.html                      # 我的订单
├── media/uploads/                               # 上传图片存储
├── fixtures/
│   └── initial_data.json                        # 预设数据种子
├── requirements.txt
└── README.md
```

---

## Phase 1: 项目初始化

### Task 1: 创建 Django 项目并配置 MySQL

**Files:**
- Create: `farm_products/manage.py` (Django 自动生成)
- Create: `farm_products/farm_products/__init__.py`, `settings.py`, `urls.py`, `wsgi.py`
- Create: `farm_products/apps/__init__.py`
- Create: `farm_products/requirements.txt`

- [ ] **Step 1: 创建虚拟环境并安装依赖**

```bash
cd d:\wfjsx1
python -m venv venv
source venv/Scripts/activate
pip install django==4.2 mysqlclient pillow scikit-learn numpy
pip freeze > farm_products/requirements.txt
```

- [ ] **Step 2: 创建 Django 项目**

```bash
cd d:\wfjsx1
django-admin startproject farm_products .
```

- [ ] **Step 3: 配置 settings.py — 数据库与基础设置**

在 `farm_products/settings.py` 中修改以下配置：

```python
# MySQL 数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'farm_products_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': 3306,
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}

# 中文国际化
LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_TZ = True

# 静态文件
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# 媒体文件（上传图片）
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# 登录重定向
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/'
```

- [ ] **Step 4: 创建 MySQL 数据库**

```sql
CREATE DATABASE farm_products_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

执行方式：`mysql -u root -p -e "CREATE DATABASE farm_products_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"`

- [ ] **Step 5: 创建 apps 和目录结构**

```bash
mkdir -p farm_products/apps
mkdir -p farm_products/static/{css,js,images}
mkdir -p farm_products/media/uploads
mkdir -p farm_products/templates/{registration,admin,user}
mkdir -p farm_products/fixtures
```

- [ ] **Step 6: 创建静态文件（CSS/JS 占位）**

```bash
touch farm_products/static/css/style.css
touch farm_products/static/js/charts.js
touch farm_products/static/js/main.js
```

- [x] **Step 7: 运行 migrate 测试数据库连通**

```bash
python manage.py migrate
```
✅ 预期：看到 "Applying contenttypes... OK" 等输出

- [ ] **Step 8: Git 初始化并首次提交**

```bash
cd d:\wfjsx1
git init
git add .
git commit -m "chore: init Django project with MySQL config"
```

---

## Phase 2: 用户模块（users app）

### Task 2: 创建 users app 与自定义 User 模型

**Files:**
- Create: `farm_products/apps/users/__init__.py`
- Create: `farm_products/apps/users/models.py`
- Modify: `farm_products/farm_products/settings.py` (注册 app + AUTH_USER_MODEL)

- [ ] **Step 1: 创建 users app**

```bash
cd d:\wfjsx1\farm_products
python manage.py startapp users apps/users
```

- [ ] **Step 2: 注册 app 并配置自定义用户模型**

修改 `farm_products/settings.py`，在 `INSTALLED_APPS` 末尾添加 `'apps.users'`，末尾追加：

```python
AUTH_USER_MODEL = 'users.User'
```

- [ ] **Step 3: 编写 User 模型**

```python
# apps/users/models.py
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
```

- [ ] **Step 4: 生成并执行 migration**

```bash
python manage.py makemigrations users
python manage.py migrate
```
✅ 预期：users 表创建成功

- [ ] **Step 5: 提交**

```bash
git add apps/users/ farm_products/settings.py
git commit -m "feat: add custom User model with role and status"
```

---

### Task 3: 用户认证视图（注册/登录/退出）

**Files:**
- Create: `farm_products/apps/users/forms.py`
- Create: `farm_products/apps/users/views.py`
- Create: `farm_products/apps/users/urls.py`
- Create: `farm_products/apps/users/decorators.py`
- Modify: `farm_products/farm_products/urls.py`

- [ ] **Step 1: 编写表单类**

```python
# apps/users/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='邮箱')
    real_name = forms.CharField(max_length=50, required=True, label='真实姓名')
    phone = forms.CharField(max_length=20, required=True, label='手机号')

    class Meta:
        model = User
        fields = ['username', 'email', 'real_name', 'phone', 'password1', 'password2']
        labels = {
            'username': '用户名',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = '用户名'
        self.fields['password'].label = '密码'
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
```

- [ ] **Step 2: 编写装饰器**

```python
# apps/users/decorators.py
from django.shortcuts import redirect
from django.http import HttpResponseForbidden

def admin_required(view_func):
    """限制仅管理员可访问"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if request.user.role != 'admin':
            return HttpResponseForbidden('无权访问')
        return view_func(request, *args, **kwargs)
    return wrapper
```

- [ ] **Step 3: 编写视图**

```python
# apps/users/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from .models import User
from .decorators import admin_required

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, '注册成功，请登录。')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'欢迎回来，{user.username}！')
            if user.role == 'admin':
                return redirect('admin_index')
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'registration/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, '已退出登录。')
    return redirect('home')
```

- [ ] **Step 4: 编写 URL 路由**

```python
# apps/users/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
```

- [ ] **Step 5: 注册到根路由**

```python
# farm_products/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('apps.users.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

- [ ] **Step 6: 提交**

```bash
git add apps/users/
git commit -m "feat: add user registration, login, logout views"
```

---

### Task 4: 用户认证页面模板

**Files:**
- Create: `farm_products/templates/base.html`
- Create: `farm_products/templates/registration/login.html`
- Create: `farm_products/templates/registration/register.html`
- Create: `farm_products/static/css/style.css` (完整内容)

- [ ] **Step 1: 编写基础模板 base.html**

```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}农产品信息管理平台{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/sweetalert2@11/dist/sweetalert2.min.css" rel="stylesheet">
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark" style="background-color: #27ae60;">
        <div class="container">
            <a class="navbar-brand" href="{% url 'home' %}">
                <i class="bi bi-flower1"></i> 农产品平台
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    {% if user.is_authenticated %}
                        {% if user.role == 'admin' %}
                            <li class="nav-item"><a class="nav-link" href="{% url 'admin_index' %}">管理后台</a></li>
                        {% endif %}
                        <li class="nav-item"><a class="nav-link" href="{% url 'cart' %}">
                            <i class="bi bi-cart3"></i> 购物车
                        </a></li>
                        <li class="nav-item"><a class="nav-link" href="{% url 'order_list' %}">我的订单</a></li>
                        <li class="nav-item"><span class="nav-link text-white">你好，{{ user.username }}</span></li>
                        <li class="nav-item"><a class="nav-link" href="{% url 'logout' %}">退出</a></li>
                    {% else %}
                        <li class="nav-item"><a class="nav-link" href="{% url 'login' %}">登录</a></li>
                        <li class="nav-item"><a class="nav-link" href="{% url 'register' %}">注册</a></li>
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>

    <div class="container mt-3">
        {% if messages %}
            {% for message in messages %}
                <div class="alert alert-{{ message.tags }} alert-dismissible fade show" role="alert">
                    {{ message }}
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            {% endfor %}
        {% endif %}
    </div>

    <main>{% block content %}{% endblock %}</main>

    <footer class="bg-light text-center py-3 mt-5 border-top">
        <p class="text-muted mb-0">&copy; 2026 农产品信息管理与数据可视化平台</p>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>
    {% load static %}
    <script src="{% static 'js/main.js' %}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
```

- [ ] **Step 2: 编写登录页模板**

```html
<!-- templates/registration/login.html -->
{% extends 'base.html' %}
{% block title %}登录{% endblock %}
{% block content %}
<div class="container mt-5">
    <div class="row justify-content-center">
        <div class="col-md-5">
            <div class="card shadow">
                <div class="card-body p-4">
                    <h3 class="text-center mb-4" style="color: #27ae60;">
                        <i class="bi bi-box-arrow-in-right"></i> 用户登录
                    </h3>
                    <form method="post" novalidate>
                        {% csrf_token %}
                        {% for field in form %}
                            <div class="mb-3">
                                <label class="form-label">{{ field.label }}</label>
                                {{ field }}
                                {% if field.errors %}
                                    <div class="text-danger small">{{ field.errors.0 }}</div>
                                {% endif %}
                            </div>
                        {% endfor %}
                        <button type="submit" class="btn w-100" style="background-color: #27ae60; color: white;">登录</button>
                    </form>
                    <p class="text-center mt-3 mb-0">还没有账号？<a href="{% url 'register' %}">立即注册</a></p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

- [ ] **Step 3: 编写注册页模板**

```html
<!-- templates/registration/register.html -->
{% extends 'base.html' %}
{% block title %}注册{% endblock %}
{% block content %}
<div class="container mt-5">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card shadow">
                <div class="card-body p-4">
                    <h3 class="text-center mb-4" style="color: #27ae60;">
                        <i class="bi bi-person-plus"></i> 用户注册
                    </h3>
                    <form method="post" novalidate>
                        {% csrf_token %}
                        {% for field in form %}
                            <div class="mb-3">
                                <label class="form-label">{{ field.label }}</label>
                                {{ field }}
                                {% if field.errors %}
                                    <div class="text-danger small">{{ field.errors.0 }}</div>
                                {% endif %}
                                {% if field.help_text %}
                                    <div class="form-text small">{{ field.help_text }}</div>
                                {% endif %}
                            </div>
                        {% endfor %}
                        <button type="submit" class="btn w-100" style="background-color: #27ae60; color: white;">注册</button>
                    </form>
                    <p class="text-center mt-3 mb-0">已有账号？<a href="{% url 'login' %}">立即登录</a></p>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

- [ ] **Step 4: 编写自定义样式 style.css**

```css
/* static/css/style.css */
:root {
    --primary-green: #27ae60;
    --dark-green: #1e8449;
    --light-bg: #f9faf5;
    --card-shadow: 0 2px 8px rgba(0,0,0,0.08);
}

body {
    background-color: var(--light-bg);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
}

/* 卡片悬停效果 */
.card {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.card:hover {
    transform: translateY(-4px);
    box-shadow: 0 4px 20px rgba(0,0,0,0.12);
}

/* 产品卡片 */
.product-card {
    border: none;
    border-radius: 12px;
    overflow: hidden;
}
.product-card img {
    height: 200px;
    object-fit: cover;
    transition: transform 0.3s ease;
}
.product-card:hover img {
    transform: scale(1.05);
}

/* 表格行悬停 */
.table-hover tbody tr:hover {
    background-color: rgba(39, 174, 96, 0.05);
}

/* 侧边栏 */
.admin-sidebar {
    min-height: calc(100vh - 56px);
    background: #1a1a2e;
}
.admin-sidebar .nav-link {
    color: #b8b8d0;
    padding: 10px 20px;
    transition: all 0.2s;
    border-radius: 6px;
    margin: 2px 8px;
}
.admin-sidebar .nav-link:hover,
.admin-sidebar .nav-link.active {
    color: white;
    background-color: var(--primary-green);
}

/* 统计卡片 */
.stat-card {
    border-left: 4px solid var(--primary-green);
    border-radius: 8px;
    padding: 16px;
    background: white;
    box-shadow: var(--card-shadow);
}

/* Toast 样式 */
.toast-container {
    position: fixed;
    top: 20px;
    right: 20px;
    z-index: 9999;
}

/* 响应式调整 */
@media (max-width: 768px) {
    .admin-sidebar {
        min-height: auto;
    }
}
```

- [ ] **Step 5: 测试登录注册流程**

```bash
python manage.py runserver
# 访问 http://localhost:8000/accounts/register/ 注册
# 访问 http://localhost:8000/accounts/login/ 登录
```

- [ ] **Step 6: 提交**

```bash
git add templates/ static/css/ apps/users/urls.py farm_products/urls.py
git commit -m "feat: add login and register page templates with base layout"
```

---

### Task 5: 管理员用户管理功能

**Files:**
- Modify: `farm_products/apps/users/views.py` (追加 user_list_view 等)
- Modify: `farm_products/apps/users/urls.py` (追加路由)
- Create: `farm_products/templates/admin/base_admin.html`
- Create: `farm_products/templates/admin/user_list.html`

- [ ] **Step 1: 编写管理员后端布局模板**

```html
<!-- templates/admin/base_admin.html -->
{% extends 'base.html' %}
{% block content %}
<div class="container-fluid">
    <div class="row">
        <nav class="col-md-2 d-md-block admin-sidebar py-3">
            <ul class="nav flex-column">
                <li class="nav-item"><span class="nav-link text-white-50 small text-uppercase">后台管理</span></li>
                <li class="nav-item">
                    <a class="nav-link {% if request.path == '/admin/' %}active{% endif %}" href="{% url 'admin_index' %}">
                        <i class="bi bi-speedometer2"></i> 管理首页
                    </a>
                </li>
                <li class="nav-item">
                    <a class="nav-link {% if '/admin/users' in request.path %}active{% endif %}" href="{% url 'admin_users' %}">
                        <i class="bi bi-people"></i> 用户管理
                    </a>
                </li>
                <li class="nav-item">
                    <a class="nav-link {% if '/admin/categories' in request.path %}active{% endif %}" href="{% url 'admin_categories' %}">
                        <i class="bi bi-tags"></i> 分类管理
                    </a>
                </li>
                <li class="nav-item">
                    <a class="nav-link {% if '/admin/products' in request.path %}active{% endif %}" href="{% url 'admin_products' %}">
                        <i class="bi bi-box-seam"></i> 农产品管理
                    </a>
                </li>
                <li class="nav-item">
                    <a class="nav-link {% if '/admin/origins' in request.path %}active{% endif %}" href="{% url 'admin_origins' %}">
                        <i class="bi bi-geo-alt"></i> 产地管理
                    </a>
                </li>
                <li class="nav-item">
                    <a class="nav-link {% if '/admin/orders' in request.path %}active{% endif %}" href="{% url 'admin_orders' %}">
                        <i class="bi bi-receipt"></i> 订单管理
                    </a>
                </li>
                <li class="nav-item">
                    <a class="nav-link {% if '/admin/prices' in request.path %}active{% endif %}" href="{% url 'admin_prices' %}">
                        <i class="bi bi-graph-up"></i> 价格管理
                    </a>
                </li>
                <li class="nav-item">
                    <a class="nav-link {% if '/admin/dashboard' in request.path %}active{% endif %}" href="{% url 'admin_dashboard' %}">
                        <i class="bi bi-bar-chart-line"></i> 数据可视化
                    </a>
                </li>
            </ul>
        </nav>
        <main class="col-md-10 ms-sm-auto px-4 py-3">
            {% block admin_content %}{% endblock %}
        </main>
    </div>
</div>
{% endblock %}
```

- [ ] **Step 2: 追加用户管理视图函数**

在 `apps/users/views.py` 末尾追加：

```python
@login_required
@admin_required
def admin_index(request):
    return render(request, 'admin/index.html')

@login_required
@admin_required
def user_list_view(request):
    users = User.objects.all().order_by('-created_at')
    return render(request, 'admin/user_list.html', {'users': users})

@login_required
@admin_required
def user_toggle_status(request, user_id):
    user = User.objects.get(id=user_id)
    if user.role == 'admin':
        messages.warning(request, '不能禁用管理员账号。')
    else:
        user.status = 'disabled' if user.status == 'active' else 'active'
        user.save()
        messages.success(request, f'用户 {user.username} 状态已更新。')
    return redirect('admin_users')

@login_required
@admin_required
def user_delete(request, user_id):
    user = User.objects.get(id=user_id)
    if user.role == 'admin':
        messages.warning(request, '不能删除管理员账号。')
    else:
        username = user.username
        user.delete()
        messages.success(request, f'用户 {username} 已删除。')
    return redirect('admin_users')
```

- [ ] **Step 3: 更新 user URL 路由**

在 `apps/users/urls.py` 追加管理路由：

```python
path('admin/', views.admin_index, name='admin_index'),
path('admin/users/', views.user_list_view, name='admin_users'),
path('admin/users/<int:user_id>/toggle/', views.user_toggle_status, name='user_toggle'),
path('admin/users/<int:user_id>/delete/', views.user_delete, name='user_delete'),
```

- [ ] **Step 4: 编写用户管理页面模板**

```html
<!-- templates/admin/user_list.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}用户管理{% endblock %}
{% block admin_content %}
<div class="d-flex justify-content-between align-items-center mb-3">
    <h4><i class="bi bi-people"></i> 用户管理</h4>
    <span class="text-muted">共 {{ users.count }} 个用户</span>
</div>
<div class="card">
    <div class="card-body">
        <table class="table table-hover">
            <thead>
                <tr>
                    <th>ID</th><th>用户名</th><th>真实姓名</th><th>邮箱</th><th>手机号</th><th>角色</th><th>状态</th><th>注册时间</th><th>操作</th>
                </tr>
            </thead>
            <tbody>
                {% for u in users %}
                <tr>
                    <td>{{ u.id }}</td>
                    <td>{{ u.username }}</td>
                    <td>{{ u.real_name }}</td>
                    <td>{{ u.email }}</td>
                    <td>{{ u.phone }}</td>
                    <td><span class="badge {% if u.role == 'admin' %}bg-danger{% else %}bg-info{% endif %}">{{ u.get_role_display }}</span></td>
                    <td><span class="badge {% if u.status == 'active' %}bg-success{% else %}bg-secondary{% endif %}">{{ u.get_status_display }}</span></td>
                    <td>{{ u.created_at|date:"Y-m-d H:i" }}</td>
                    <td>
                        {% if u.role != 'admin' %}
                            <a href="{% url 'user_toggle' u.id %}" class="btn btn-sm {% if u.status == 'active' %}btn-warning{% else %}btn-success{% endif %}"
                               onclick="return confirm('确定{{ u.status|yesno:'禁用,启用' }}该用户？')">
                                {{ u.status|yesno:'禁用,启用' }}
                            </a>
                            <a href="{% url 'user_delete' u.id %}" class="btn btn-sm btn-danger"
                               onclick="return confirm('确定删除用户 {{ u.username }}？此操作不可恢复。')">删除</a>
                        {% endif %}
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}
```

- [ ] **Step 5: 编写管理首页模板（占位）**

```html
<!-- templates/admin/index.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}管理首页{% endblock %}
{% block admin_content %}
<h4><i class="bi bi-speedometer2"></i> 管理首页</h4>
<p class="text-muted">欢迎进入农产品信息管理后台。</p>
{% endblock %}
```

- [ ] **Step 6: 创建预置管理员账号**

在后续 data migration 中创建。先手动创建用于测试：

```bash
python manage.py shell -c "
from apps.users.models import User
User.objects.create_superuser('admin', 'admin@farm.com', 'admin123', role='admin', real_name='系统管理员')
"
```

- [ ] **Step 7: 提交**

```bash
git add apps/users/ templates/admin/
git commit -m "feat: add admin user management with sidebar layout"
```

---

## Phase 3: 产品模块（products app）

### Task 6: Products app 模型 — Category, Origin, Product

**Files:**
- Create: `farm_products/apps/products/__init__.py`
- Create: `farm_products/apps/products/models.py`

- [ ] **Step 1: 创建 products app**

```bash
cd d:\wfjsx1\farm_products
python manage.py startapp products apps/products
```

- [ ] **Step 2: 注册 app**

在 `settings.py` 的 `INSTALLED_APPS` 添加 `'apps.products'`。

- [ ] **Step 3: 编写三个模型**

```python
# apps/products/models.py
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
```

- [ ] **Step 4: 执行 migration**

```bash
python manage.py makemigrations products
python manage.py migrate
```
✅ 预期：categories、origins、products 三表创建成功

- [ ] **Step 5: 提交**

```bash
git add apps/products/
git commit -m "feat: add Category, Origin, Product models"
```

---

### Task 7: 分类管理 CRUD（管理员）

**Files:**
- Create: `farm_products/apps/products/forms.py`
- Create: `farm_products/apps/products/views.py` (只含分类部分)
- Create: `farm_products/apps/products/urls.py`
- Create: `farm_products/templates/admin/category_list.html`
- Modify: `farm_products/farm_products/urls.py` (注册路由)

- [ ] **Step 1: 编写表单**

```python
# apps/products/forms.py
from django import forms
from .models import Category, Product, Origin

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'status']
        labels = {
            'name': '分类名称',
            'description': '分类描述',
            'status': '状态',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
```

- [ ] **Step 2: 编写分类视图**

```python
# apps/products/views.py（分类部分）
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from apps.users.decorators import admin_required
from .models import Category, Product, Origin
from .forms import CategoryForm

@login_required
@admin_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'admin/category_list.html', {'categories': categories})

@login_required
@admin_required
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '分类添加成功。')
            return redirect('admin_categories')
    else:
        form = CategoryForm()
    return render(request, 'admin/category_list.html', {'categories': Category.objects.all(), 'form': form})

@login_required
@admin_required
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, '分类修改成功。')
            return redirect('admin_categories')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'admin/category_list.html', {
        'categories': Category.objects.all(),
        'form': form,
        'edit_category': category,
    })

@login_required
@admin_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if category.products.exists():
        messages.warning(request, f'分类"{category.name}"下仍有农产品，请先处理关联数据。')
    else:
        name = category.name
        category.delete()
        messages.success(request, f'分类"{name}"已删除。')
    return redirect('admin_categories')

@login_required
@admin_required
def category_toggle(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.status = 'disabled' if category.status == 'active' else 'active'
    category.save()
    messages.success(request, f'分类"{category.name}"已{category.get_status_display()}。')
    return redirect('admin_categories')
```

- [ ] **Step 3: 编写 URL**

```python
# apps/products/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('admin/categories/', views.category_list, name='admin_categories'),
    path('admin/categories/create/', views.category_create, name='category_create'),
    path('admin/categories/<int:pk>/edit/', views.category_edit, name='category_edit'),
    path('admin/categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('admin/categories/<int:pk>/toggle/', views.category_toggle, name='category_toggle'),
]
```

- [ ] **Step 4: 注册到根路由**

```python
# farm_products/urls.py 添加
path('', include('apps.products.urls')),
```

- [ ] **Step 5: 编写分类管理模板（含模态框）**

```html
<!-- templates/admin/category_list.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}分类管理{% endblock %}
{% block admin_content %}
<div class="d-flex justify-content-between align-items-center mb-3">
    <h4><i class="bi bi-tags"></i> 分类管理</h4>
    <button class="btn btn-success" data-bs-toggle="modal" data-bs-target="#categoryModal" onclick="resetForm()">
        <i class="bi bi-plus-lg"></i> 新增分类
    </button>
</div>
<div class="card">
    <div class="card-body">
        <table class="table table-hover">
            <thead><tr><th>ID</th><th>名称</th><th>描述</th><th>状态</th><th>创建时间</th><th>操作</th></tr></thead>
            <tbody>
                {% for c in categories %}
                <tr>
                    <td>{{ c.id }}</td>
                    <td>{{ c.name }}</td>
                    <td>{{ c.description|truncatechars:30 }}</td>
                    <td><span class="badge {% if c.status == 'active' %}bg-success{% else %}bg-secondary{% endif %}">{{ c.get_status_display }}</span></td>
                    <td>{{ c.created_at|date:"Y-m-d" }}</td>
                    <td>
                        <button class="btn btn-sm btn-outline-primary" onclick="editCategory({{ c.id }}, '{{ c.name|escapejs }}', '{{ c.description|escapejs }}', '{{ c.status }}')">编辑</button>
                        <a href="{% url 'category_toggle' c.id %}" class="btn btn-sm btn-outline-warning">{{ c.status|yesno:'停用,启用' }}</a>
                        <a href="{% url 'category_delete' c.id %}" class="btn btn-sm btn-outline-danger" onclick="return confirm('确定删除？')">删除</a>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>

<!-- 新建/编辑模态框 -->
<div class="modal fade" id="categoryModal" tabindex="-1">
    <div class="modal-dialog">
        <div class="modal-content">
            <form method="post" id="categoryForm" action="{% url 'category_create' %}">
                {% csrf_token %}
                <div class="modal-header"><h5 class="modal-title" id="modalTitle">新增分类</h5><button type="button" class="btn-close" data-bs-dismiss="modal"></button></div>
                <div class="modal-body">
                    <input type="hidden" name="edit_id" id="edit_id">
                    {{ form.as_p }}
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
                    <button type="submit" class="btn btn-success">保存</button>
                </div>
            </form>
        </div>
    </div>
</div>

<script>
function resetForm() {
    document.getElementById('modalTitle').textContent = '新增分类';
    document.getElementById('categoryForm').action = '{% url "category_create" %}';
    document.getElementById('edit_id').value = '';
    document.querySelector('#categoryForm [name=name]').value = '';
    document.querySelector('#categoryForm [name=description]').value = '';
    document.querySelector('#categoryForm [name=status]').value = 'active';
}
function editCategory(id, name, desc, status) {
    document.getElementById('modalTitle').textContent = '编辑分类';
    document.getElementById('categoryForm').action = '/admin/categories/' + id + '/edit/';
    document.getElementById('edit_id').value = id;
    document.querySelector('#categoryForm [name=name]').value = name;
    document.querySelector('#categoryForm [name=description]').value = desc;
    document.querySelector('#categoryForm [name=status]').value = status;
    new bootstrap.Modal(document.getElementById('categoryModal')).show();
}
</script>
{% endblock %}
```

- [ ] **Step 6: 提交**

```bash
git add apps/products/ templates/admin/category_list.html farm_products/urls.py
git commit -m "feat: add category CRUD with modal form"
```

---

### Task 8: 产地管理 CRUD（管理员）

- [ ] **Step 1: 追加 OriginForm 到 forms.py**

```python
# 追加到 apps/products/forms.py
class OriginForm(forms.ModelForm):
    class Meta:
        model = Origin
        fields = ['province', 'city', 'district', 'specialty', 'description']
        labels = {
            'province': '省份', 'city': '城市', 'district': '地区名称',
            'specialty': '特色农产品', 'description': '产地介绍',
        }
        widgets = {
            'province': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'district': forms.TextInput(attrs={'class': 'form-control'}),
            'specialty': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
```

- [ ] **Step 2: 追加产地视图函数到 views.py**

```python
@login_required
@admin_required
def origin_list(request):
    origins = Origin.objects.all()
    q = request.GET.get('q', '')
    if q:
        origins = origins.filter(province__icontains=q) | origins.filter(city__icontains=q) | origins.filter(district__icontains=q)
    return render(request, 'admin/origin_list.html', {'origins': origins.distinct(), 'q': q})

@login_required
@admin_required
def origin_create(request):
    if request.method == 'POST':
        form = OriginForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '产地添加成功。')
            return redirect('admin_origins')
    else:
        form = OriginForm()
    return render(request, 'admin/origin_list.html', {'origins': Origin.objects.all(), 'form': form})

@login_required
@admin_required
def origin_edit(request, pk):
    origin = get_object_or_404(Origin, pk=pk)
    if request.method == 'POST':
        form = OriginForm(request.POST, instance=origin)
        if form.is_valid():
            form.save()
            messages.success(request, '产地修改成功。')
            return redirect('admin_origins')
    else:
        form = OriginForm(instance=origin)
    return render(request, 'admin/origin_list.html', {'origins': Origin.objects.all(), 'form': form, 'edit_origin': origin})

@login_required
@admin_required
def origin_delete(request, pk):
    origin = get_object_or_404(Origin, pk=pk)
    if origin.products.exists():
        messages.warning(request, f'产地"{origin.district}"下仍有农产品，请先处理关联数据。')
    else:
        name = origin.district
        origin.delete()
        messages.success(request, f'产地"{name}"已删除。')
    return redirect('admin_origins')
```

- [ ] **Step 3: 追加路由**

```python
# 追加到 apps/products/urls.py
path('admin/origins/', views.origin_list, name='admin_origins'),
path('admin/origins/create/', views.origin_create, name='origin_create'),
path('admin/origins/<int:pk>/edit/', views.origin_edit, name='origin_edit'),
path('admin/origins/<int:pk>/delete/', views.origin_delete, name='origin_delete'),
```

- [ ] **Step 4: 编写产地管理模板**

```html
<!-- templates/admin/origin_list.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}产地管理{% endblock %}
{% block admin_content %}
<div class="d-flex justify-content-between align-items-center mb-3">
    <h4><i class="bi bi-geo-alt"></i> 产地管理</h4>
    <button class="btn btn-success" data-bs-toggle="modal" data-bs-target="#originModal" onclick="resetOriginForm()">
        <i class="bi bi-plus-lg"></i> 新增产地
    </button>
</div>
<div class="card mb-3">
    <div class="card-body">
        <form method="get" class="row g-2">
            <div class="col-md-4">
                <input type="text" name="q" class="form-control" placeholder="搜省份/城市/地区..." value="{{ q }}">
            </div>
            <div class="col-auto"><button type="submit" class="btn btn-outline-success">搜索</button></div>
        </form>
    </div>
</div>
<div class="card">
    <div class="card-body">
        <table class="table table-hover">
            <thead><tr><th>ID</th><th>省份</th><th>城市</th><th>地区</th><th>特色农产品</th><th>操作</th></tr></thead>
            <tbody>
                {% for o in origins %}
                <tr>
                    <td>{{ o.id }}</td>
                    <td>{{ o.province }}</td>
                    <td>{{ o.city }}</td>
                    <td>{{ o.district }}</td>
                    <td>{{ o.specialty }}</td>
                    <td>
                        <button class="btn btn-sm btn-outline-primary" onclick="editOrigin({{ o.id }}, '{{ o.province|escapejs }}', '{{ o.city|escapejs }}', '{{ o.district|escapejs }}', '{{ o.specialty|escapejs }}', '{{ o.description|escapejs }}')">编辑</button>
                        <a href="{% url 'origin_delete' o.id %}" class="btn btn-sm btn-outline-danger" onclick="return confirm('确定删除？')">删除</a>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>

<!-- 模态框（结构与分类类似，省略完整代码） -->
<div class="modal fade" id="originModal" tabindex="-1">
    <div class="modal-dialog modal-lg">
        <div class="modal-content">
            <form method="post" id="originForm" action="{% url 'origin_create' %}">
                {% csrf_token %}
                <div class="modal-header"><h5 class="modal-title" id="originModalTitle">新增产地</h5><button type="button" class="btn-close" data-bs-dismiss="modal"></button></div>
                <div class="modal-body">{{ form.as_p }}</div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
                    <button type="submit" class="btn btn-success">保存</button>
                </div>
            </form>
        </div>
    </div>
</div>
<script>
function resetOriginForm() {
    document.getElementById('originModalTitle').textContent = '新增产地';
    document.getElementById('originForm').action = '{% url "origin_create" %}';
    document.getElementById('originForm').reset();
}
function editOrigin(id, prov, city, dist, spec, desc) {
    document.getElementById('originModalTitle').textContent = '编辑产地';
    document.getElementById('originForm').action = '/admin/origins/' + id + '/edit/';
    document.querySelector('#originForm [name=province]').value = prov;
    document.querySelector('#originForm [name=city]').value = city;
    document.querySelector('#originForm [name=district]').value = dist;
    document.querySelector('#originForm [name=specialty]').value = spec;
    document.querySelector('#originForm [name=description]').value = desc;
    new bootstrap.Modal(document.getElementById('originModal')).show();
}
</script>
{% endblock %}
```

- [ ] **Step 5: 提交**

```bash
git add apps/products/ templates/admin/
git commit -m "feat: add origin CRUD with search"
```

---

### Task 9: 农产品管理 CRUD（管理员）含图片上传

**Files:**
- Modify: `farm_products/apps/products/forms.py` (追加 ProductForm)
- Modify: `farm_products/apps/products/views.py` (追加 product CRUD)
- Modify: `farm_products/apps/products/urls.py` (追加路由)
- Create: `farm_products/templates/admin/product_list.html`
- Create: `farm_products/templates/admin/product_form.html`
- Create: `farm_products/static/js/main.js` (图片预览 + 通用函数)

- [ ] **Step 1: 追加 ProductForm**

```python
# 追加到 apps/products/forms.py
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'origin', 'retail_price', 'stock', 'unit', 'image', 'description', 'is_listed']
        labels = {
            'name': '农产品名称', 'category': '所属分类', 'origin': '产地',
            'retail_price': '零售价格（元）', 'stock': '库存数量', 'unit': '计量单位',
            'image': '产品图片', 'description': '产品描述', 'is_listed': '上架',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'origin': forms.Select(attrs={'class': 'form-select'}),
            'retail_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'unit': forms.Select(attrs={'class': 'form-select'}),
            'image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/jpeg,image/png'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'is_listed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
```

- [ ] **Step 2: 追加农产品视图**

```python
# 追加到 apps/products/views.py
@login_required
@admin_required
def product_list(request):
    products = Product.objects.select_related('category', 'origin').all()
    q = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    if q:
        products = products.filter(name__icontains=q)
    if category_id:
        products = products.filter(category_id=category_id)
    categories = Category.objects.filter(status='active')
    return render(request, 'admin/product_list.html', {
        'products': products, 'q': q, 'categories': categories, 'selected_category': int(category_id) if category_id else None,
    })

@login_required
@admin_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '农产品添加成功。')
            return redirect('admin_products')
    else:
        form = ProductForm()
    return render(request, 'admin/product_form.html', {'form': form, 'is_edit': False})

@login_required
@admin_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, '农产品修改成功。')
            return redirect('admin_products')
    else:
        form = ProductForm(instance=product)
    return render(request, 'admin/product_form.html', {'form': form, 'is_edit': True, 'product': product})

@login_required
@admin_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    name = product.name
    product.delete()
    messages.success(request, f'农产品"{name}"已删除。')
    return redirect('admin_products')

@login_required
@admin_required
def product_toggle(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.is_listed = not product.is_listed
    product.save()
    action = '上架' if product.is_listed else '下架'
    messages.success(request, f'"{product.name}"已{action}。')
    return redirect('admin_products')
```

- [ ] **Step 3: 追加路由**

```python
path('admin/products/', views.product_list, name='admin_products'),
path('admin/products/create/', views.product_create, name='product_create'),
path('admin/products/<int:pk>/edit/', views.product_edit, name='product_edit'),
path('admin/products/<int:pk>/delete/', views.product_delete, name='product_delete'),
path('admin/products/<int:pk>/toggle/', views.product_toggle, name='product_toggle'),
```

- [ ] **Step 4: 编写农产品列表模板**

```html
<!-- templates/admin/product_list.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}农产品管理{% endblock %}
{% block admin_content %}
<div class="d-flex justify-content-between align-items-center mb-3">
    <h4><i class="bi bi-box-seam"></i> 农产品管理</h4>
    <a href="{% url 'product_create' %}" class="btn btn-success"><i class="bi bi-plus-lg"></i> 新增农产品</a>
</div>
<div class="card mb-3"><div class="card-body">
    <form method="get" class="row g-2">
        <div class="col-md-4"><input type="text" name="q" class="form-control" placeholder="搜索产品名称..." value="{{ q }}"></div>
        <div class="col-md-3">
            <select name="category" class="form-select">
                <option value="">全部分类</option>
                {% for c in categories %}
                <option value="{{ c.id }}" {% if selected_category == c.id %}selected{% endif %}>{{ c.name }}</option>
                {% endfor %}
            </select>
        </div>
        <div class="col-auto"><button type="submit" class="btn btn-outline-success">搜索</button></div>
    </form>
</div></div>
<div class="card"><div class="card-body">
    <table class="table table-hover">
        <thead><tr><th>图片</th><th>ID</th><th>名称</th><th>分类</th><th>产地</th><th>价格(元)</th><th>库存</th><th>单位</th><th>上架</th><th>操作</th></tr></thead>
        <tbody>
            {% for p in products %}
            <tr>
                <td>
                    {% if p.image %}
                    <img src="{{ p.image.url }}" width="40" height="40" style="object-fit:cover;border-radius:4px;">
                    {% else %}
                    <i class="bi bi-image text-muted" style="font-size:1.5rem;"></i>
                    {% endif %}
                </td>
                <td>{{ p.id }}</td>
                <td>{{ p.name }}</td>
                <td>{{ p.category.name }}</td>
                <td>{{ p.origin.district }}</td>
                <td class="fw-bold text-danger">¥{{ p.retail_price }}</td>
                <td>{{ p.stock }}</td>
                <td>{{ p.unit }}</td>
                <td><span class="badge {% if p.is_listed %}bg-success{% else %}bg-secondary{% endif %}">{{ p.is_listed|yesno:'上架,下架' }}</span></td>
                <td>
                    <a href="{% url 'product_edit' p.id %}" class="btn btn-sm btn-outline-primary">编辑</a>
                    <a href="{% url 'product_toggle' p.id %}" class="btn btn-sm btn-outline-warning">{{ p.is_listed|yesno:'下架,上架' }}</a>
                    <a href="{% url 'product_delete' p.id %}" class="btn btn-sm btn-outline-danger" onclick="return confirm('确定删除？')">删除</a>
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</div></div>
{% endblock %}
```

- [ ] **Step 5: 编写农产品表单模板（含图片预览）**

```html
<!-- templates/admin/product_form.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}{{ is_edit|yesno:'编辑,新增' }}农产品{% endblock %}
{% block admin_content %}
<div class="card">
    <div class="card-header"><h5 class="mb-0"><i class="bi bi-box-seam"></i> {{ is_edit|yesno:'编辑,新增' }}农产品</h5></div>
    <div class="card-body">
        <form method="post" enctype="multipart/form-data" novalidate>
            {% csrf_token %}
            <div class="row">
                <div class="col-md-8">
                    {% for field in form %}
                        {% if field.name != 'is_listed' %}
                            <div class="mb-3">
                                <label class="form-label">{{ field.label }}</label>
                                {{ field }}
                                {% if field.errors %}<div class="text-danger small">{{ field.errors.0 }}</div>{% endif %}
                            </div>
                        {% endif %}
                    {% endfor %}
                    <div class="mb-3 form-check">
                        <input type="checkbox" name="is_listed" id="id_is_listed" class="form-check-input"
                               {% if form.instance.is_listed or not is_edit %}checked{% endif %}>
                        <label class="form-check-label" for="id_is_listed">上架（勾选后前台可见）</label>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card bg-light">
                        <div class="card-body text-center">
                            <label class="form-label">图片预览</label>
                            <img id="imagePreview"
                                 src="{% if is_edit and product.image %}{{ product.image.url }}{% endif %}"
                                 class="img-fluid rounded mb-2"
                                 style="max-height:200px; {% if not is_edit or not product.image %}display:none;{% endif %}">
                            <p id="noImageText" class="text-muted small {% if is_edit and product.image %}d-none{% endif %}">暂无图片</p>
                        </div>
                    </div>
                </div>
            </div>
            <div class="mt-3">
                <button type="submit" class="btn btn-success me-2">保存</button>
                <a href="{% url 'admin_products' %}" class="btn btn-secondary">取消</a>
            </div>
        </form>
    </div>
</div>
{% endblock %}
{% block extra_js %}
<script>
// 图片上传预览
document.querySelector('input[type=file]').addEventListener('change', function(e) {
    const file = e.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(ev) {
            document.getElementById('imagePreview').src = ev.target.result;
            document.getElementById('imagePreview').style.display = '';
            document.getElementById('noImageText').classList.add('d-none');
        };
        reader.readAsDataURL(file);
    }
});
</script>
{% endblock %}
```

- [ ] **Step 6: 编写 main.js**

```javascript
// static/js/main.js
// 通用 SweetAlert2 删除确认（全局可用）
document.addEventListener('DOMContentLoaded', function() {
    // 所有带 class="delete-confirm" 的按钮使用 SweetAlert2
    document.querySelectorAll('.delete-confirm').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const url = this.getAttribute('href');
            Swal.fire({
                title: '确定删除？',
                text: '此操作不可恢复！',
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#d33',
                cancelButtonColor: '#6c757d',
                confirmButtonText: '确认删除',
                cancelButtonText: '取消'
            }).then(result => {
                if (result.isConfirmed) window.location.href = url;
            });
        });
    });
});
```

- [ ] **Step 7: 提交**

```bash
git add apps/products/ templates/admin/ static/js/
git commit -m "feat: add product CRUD with image upload preview"
```

---

### Task 10: 用户前台 — 首页产品浏览与产品详情

**Files:**
- Modify: `farm_products/apps/products/views.py` (追加前台浏览视图)
- Modify: `farm_products/apps/products/urls.py` (追加前台路由)
- Create: `farm_products/templates/user/product_list.html`
- Create: `farm_products/templates/user/product_detail.html`

- [ ] **Step 1: 追加前台视图**

```python
# 追加到 apps/products/views.py（不需要 @admin_required）
def home(request):
    """首页 — 产品浏览"""
    products = Product.objects.filter(is_listed=True).select_related('category', 'origin')
    q = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    if q:
        products = products.filter(name__icontains=q) | products.filter(description__icontains=q)
    if category_id:
        products = products.filter(category_id=category_id)
    categories = Category.objects.filter(status='active')
    return render(request, 'user/product_list.html', {
        'products': products.distinct(), 'q': q, 'categories': categories,
        'selected_category': int(category_id) if category_id else None,
    })

def product_detail(request, pk):
    """产品详情"""
    product = get_object_or_404(Product.objects.filter(is_listed=True).select_related('category', 'origin'), pk=pk)
    return render(request, 'user/product_detail.html', {'product': product})
```

- [ ] **Step 2: 追加路由**

```python
# 追加到 apps/products/urls.py
path('', views.home, name='home'),
path('<int:pk>/', views.product_detail, name='product_detail'),
```

- [ ] **Step 3: 编写首页模板（产品卡片网格）**

```html
<!-- templates/user/product_list.html -->
{% extends 'base.html' %}
{% block title %}农产品浏览{% endblock %}
{% block content %}
<div class="container mt-4">
    <!-- 顶栏 -->
    <div class="row mb-4">
        <div class="col-md-6">
            <form method="get" class="input-group">
                <input type="text" name="q" class="form-control" placeholder="搜索农产品..." value="{{ q }}">
                <button class="btn btn-success" type="submit"><i class="bi bi-search"></i> 搜索</button>
            </form>
        </div>
    </div>

    <!-- 分类标签 -->
    <div class="mb-4 d-flex flex-wrap gap-2">
        <a href="{% url 'home' %}" class="btn btn-sm {% if not selected_category %}btn-success{% else %}btn-outline-success{% endif %}">全部</a>
        {% for c in categories %}
        <a href="?{% if q %}q={{ q }}&{% endif %}category={{ c.id }}" class="btn btn-sm {% if selected_category == c.id %}btn-success{% else %}btn-outline-success{% endif %}">{{ c.name }}</a>
        {% endfor %}
    </div>

    <!-- 产品卡片网格 -->
    <div class="row row-cols-1 row-cols-sm-2 row-cols-md-3 row-cols-lg-4 g-4">
        {% for p in products %}
        <div class="col">
            <div class="card product-card h-100 shadow-sm">
                {% if p.image %}
                <img src="{{ p.image.url }}" class="card-img-top" alt="{{ p.name }}" onerror="this.src='data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 width=%22240%22 height=%22200%22><rect fill=%22%23ddd%22 width=%22240%22 height=%22200%22/><text x=%2250%25%22 y=%2250%25%22 dominant-baseline=%22middle%22 text-anchor=%22middle%22 fill=%22%23999%22>暂无图片</text></svg>'">
                {% else %}
                <div class="bg-light d-flex align-items-center justify-content-center" style="height:200px;">
                    <i class="bi bi-image text-muted" style="font-size:3rem;"></i>
                </div>
                {% endif %}
                <div class="card-body">
                    <span class="badge bg-success mb-1">{{ p.category.name }}</span>
                    <h6 class="card-title">{{ p.name }}</h6>
                    <p class="text-muted small mb-1"><i class="bi bi-geo-alt"></i> {{ p.origin.province }} {{ p.origin.district }}</p>
                    <p class="card-text">
                        <span class="text-danger fw-bold fs-5">¥{{ p.retail_price }}</span>
                        <small class="text-muted">/{{ p.unit }}</small>
                        <span class="ms-2 text-muted small">库存 {{ p.stock }}</span>
                    </p>
                    <a href="{% url 'product_detail' p.id %}" class="btn btn-outline-success btn-sm w-100">查看详情</a>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center py-5">
            <i class="bi bi-inbox" style="font-size:3rem;color:#ccc;"></i>
            <p class="text-muted mt-2">暂无产品，请稍后再来</p>
        </div>
        {% endfor %}
    </div>
</div>
{% endblock %}
```

- [ ] **Step 4: 编写产品详情模板**

```html
<!-- templates/user/product_detail.html -->
{% extends 'base.html' %}
{% block title %}{{ product.name }}{% endblock %}
{% block content %}
<div class="container mt-4">
    <nav aria-label="breadcrumb">
        <ol class="breadcrumb">
            <li class="breadcrumb-item"><a href="{% url 'home' %}">首页</a></li>
            <li class="breadcrumb-item"><a href="?category={{ product.category.id }}">{{ product.category.name }}</a></li>
            <li class="breadcrumb-item active">{{ product.name }}</li>
        </ol>
    </nav>
    <div class="row">
        <div class="col-md-5">
            {% if product.image %}
            <img src="{{ product.image.url }}" class="img-fluid rounded shadow" alt="{{ product.name }}">
            {% else %}
            <div class="bg-light rounded d-flex align-items-center justify-content-center" style="height:350px;">
                <i class="bi bi-image text-muted" style="font-size:5rem;"></i>
            </div>
            {% endif %}
        </div>
        <div class="col-md-7">
            <h3>{{ product.name }}</h3>
            <p class="text-muted"><i class="bi bi-geo-alt"></i> 产地：{{ product.origin.province }} {{ product.origin.city }} {{ product.origin.district }}</p>
            <p><span class="badge bg-success">{{ product.category.name }}</span> <span class="badge bg-info">单位：{{ product.unit }}</span></p>
            <hr>
            <p class="fs-4 fw-bold text-danger">¥{{ product.retail_price }} <small class="text-muted fs-6">/{{ product.unit }}</small></p>
            <p class="text-muted">库存：{{ product.stock }} {{ product.unit }}</p>
            <p>{{ product.description|linebreaks }}</p>
            <hr>
            {% if user.is_authenticated and user.role == 'user' %}
            <form method="post" action="{% url 'cart_add' product.id %}" class="row g-2">
                {% csrf_token %}
                <div class="col-auto">
                    <input type="number" name="quantity" value="1" min="1" max="{{ product.stock }}" class="form-control" style="width:80px;">
                </div>
                <div class="col-auto">
                    <button type="submit" class="btn btn-success"><i class="bi bi-cart-plus"></i> 加入购物车</button>
                </div>
            </form>
            {% elif not user.is_authenticated %}
            <a href="{% url 'login' %}" class="btn btn-success">登录后购买</a>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}
```

- [ ] **Step 5: 提交**

```bash
git add apps/products/ templates/user/
git commit -m "feat: add product browse homepage and detail page"
```

---

## Phase 4: 订单模块（orders app）

### Task 11: Orders app 模型 — Order, OrderItem, CartItem

**Files:**
- Create: `farm_products/apps/orders/__init__.py`
- Create: `farm_products/apps/orders/models.py`

- [ ] **Step 1: 创建 orders app**

```bash
cd d:\wfjsx1\farm_products
python manage.py startapp orders apps/orders
```

- [ ] **Step 2: 注册到 settings.py**，添加 `'apps.orders'`。

- [ ] **Step 3: 编写三个模型**

```python
# apps/orders/models.py
from django.db import models
from django.conf import settings

class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', '待支付'),
        ('paid', '已支付'),
        ('shipping', '待发货'),
        ('shipped', '已发货'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,
                              verbose_name='用户', related_name='orders', db_column='user_id')
    total_amount = models.DecimalField('订单总金额', max_digits=10, decimal_places=2)
    status = models.CharField('订单状态', max_length=20, choices=STATUS_CHOICES, default='pending')
    address = models.TextField('收货地址', blank=True)
    created_at = models.DateTimeField('下单时间', auto_now_add=True)
    paid_at = models.DateTimeField('支付时间', null=True, blank=True)
    shipped_at = models.DateTimeField('发货时间', null=True, blank=True)
    completed_at = models.DateTimeField('完成时间', null=True, blank=True)

    class Meta:
        db_table = 'orders'
        verbose_name = '订单'
        verbose_name_plural = verbose_name
        ordering = ['-created_at']

    def __str__(self):
        return f'订单 #{self.id} - {self.user.username}'


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='订单',
                               related_name='items', db_column='order_id')
    product = models.ForeignKey('products.Product', on_delete=models.PROTECT,
                                 verbose_name='农产品', db_column='product_id')
    quantity = models.IntegerField('购买数量')
    unit_price = models.DecimalField('下单时单价', max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'order_items'
        verbose_name = '订单明细'
        verbose_name_plural = verbose_name

    def subtotal(self):
        return self.unit_price * self.quantity


class CartItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                              verbose_name='用户', related_name='cart_items', db_column='user_id')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE,
                                 verbose_name='农产品', db_column='product_id')
    quantity = models.IntegerField('数量', default=1)

    class Meta:
        db_table = 'cart_items'
        verbose_name = '购物车'
        verbose_name_plural = verbose_name
        unique_together = ['user', 'product']

    def __str__(self):
        return f'{self.user.username} 购物车: {self.product.name} x{self.quantity}'
```

- [ ] **Step 4: 执行 migration**

```bash
python manage.py makemigrations orders
python manage.py migrate
```

- [ ] **Step 5: 提交**

```bash
git add apps/orders/
git commit -m "feat: add Order, OrderItem, CartItem models"
```

---

### Task 12: 购物车功能（用户端）

**Files:**
- Create: `farm_products/apps/orders/views.py` (购物车部分)
- Create: `farm_products/apps/orders/urls.py`
- Create: `farm_products/templates/user/cart.html`
- Modify: `farm_products/farm_products/urls.py`

- [ ] **Step 1: 编写购物车视图**

```python
# apps/orders/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.products.models import Product
from .models import CartItem

@login_required
def cart_view(request):
    if request.user.role != 'user':
        return redirect('home')
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(item.product.retail_price * item.quantity for item in cart_items)
    return render(request, 'user/cart.html', {'cart_items': cart_items, 'total': total})

@login_required
def cart_add(request, product_id):
    if request.user.role != 'user':
        messages.warning(request, '仅普通用户可使用购物车。')
        return redirect('home')
    product = get_object_or_404(Product, id=product_id, is_listed=True)
    quantity = int(request.POST.get('quantity', 1))
    if quantity > product.stock:
        messages.warning(request, f'库存不足，当前库存 {product.stock} {product.unit}。')
        return redirect('product_detail', pk=product_id)

    cart_item, created = CartItem.objects.get_or_create(
        user=request.user, product=product,
        defaults={'quantity': quantity}
    )
    if not created:
        new_qty = cart_item.quantity + quantity
        if new_qty > product.stock:
            messages.warning(request, f'购物车已有 {cart_item.quantity}，总数量超过库存 ({product.stock})。')
            return redirect('product_detail', pk=product_id)
        cart_item.quantity = new_qty
        cart_item.save()
    messages.success(request, f'{product.name} x{quantity} 已加入购物车。')
    return redirect('cart')

@login_required
def cart_update(request, cart_id):
    item = get_object_or_404(CartItem, id=cart_id, user=request.user)
    if request.method == 'POST':
        qty = int(request.POST.get('quantity', 1))
        if qty > item.product.stock:
            messages.warning(request, f'库存不足。')
        else:
            item.quantity = qty
            item.save()
    return redirect('cart')

@login_required
def cart_remove(request, cart_id):
    item = get_object_or_404(CartItem, id=cart_id, user=request.user)
    item.delete()
    messages.success(request, f'{item.product.name} 已从购物车移除。')
    return redirect('cart')
```

- [ ] **Step 2: 编写 URL**

```python
# apps/orders/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/update/<int:cart_id>/', views.cart_update, name='cart_update'),
    path('cart/remove/<int:cart_id>/', views.cart_remove, name='cart_remove'),
]
```

- [ ] **Step 3: 注册到根路由**，添加 `path('', include('apps.orders.urls'))`。

- [ ] **Step 4: 编写购物车模板**

```html
<!-- templates/user/cart.html -->
{% extends 'base.html' %}
{% block title %}购物车{% endblock %}
{% block content %}
<div class="container mt-4">
    <h4><i class="bi bi-cart3"></i> 我的购物车</h4>
    {% if cart_items %}
    <div class="card"><div class="card-body">
        <table class="table table-hover align-middle">
            <thead><tr><th><input type="checkbox" id="selectAll" checked></th><th>产品</th><th>单价</th><th>数量</th><th>小计</th><th>操作</th></tr></thead>
            <tbody>
                {% for item in cart_items %}
                <tr>
                    <td><input type="checkbox" class="cart-checkbox" data-price="{{ item.product.retail_price }}" data-qty="{{ item.quantity }}" checked></td>
                    <td>
                        <div class="d-flex align-items-center gap-2">
                            {% if item.product.image %}
                            <img src="{{ item.product.image.url }}" width="48" height="48" style="object-fit:cover;border-radius:6px;">
                            {% endif %}
                            <span>{{ item.product.name }}</span>
                        </div>
                    </td>
                    <td class="text-danger">¥{{ item.product.retail_price }}</td>
                    <td>
                        <form method="post" action="{% url 'cart_update' item.id %}" class="d-flex align-items-center gap-1">
                            {% csrf_token %}
                            <input type="number" name="quantity" value="{{ item.quantity }}" min="1" max="{{ item.product.stock }}" class="form-control form-control-sm" style="width:70px;">
                            <button type="submit" class="btn btn-sm btn-outline-success">更新</button>
                        </form>
                    </td>
                    <td class="fw-bold">¥{{ item.product.retail_price|floatformat:2|add:0 }}</td>
                    <td><a href="{% url 'cart_remove' item.id %}" class="btn btn-sm btn-outline-danger" onclick="return confirm('确定移除？')">移除</a></td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
        <div class="d-flex justify-content-between align-items-center mt-3">
            <div>
                <button id="batchDelete" class="btn btn-outline-danger btn-sm"><i class="bi bi-trash"></i> 批量删除选中</button>
            </div>
            <div class="text-end">
                <p class="mb-1">已选商品总计：<span id="selectedTotal" class="fs-4 fw-bold text-danger">¥{{ total }}</span></p>
                <a href="{% url 'order_create' %}" class="btn btn-success btn-lg"><i class="bi bi-bag-check"></i> 结算选中商品</a>
            </div>
        </div>
    </div></div>
    {% else %}
    <div class="text-center py-5">
        <i class="bi bi-cart-x" style="font-size:4rem;color:#ccc;"></i>
        <p class="text-muted mt-3">购物车是空的</p>
        <a href="{% url 'home' %}" class="btn btn-success">去逛逛</a>
    </div>
    {% endif %}
</div>
{% endblock %}
{% block extra_js %}
<script>
// 计算选中商品总价
function updateTotal() {
    let total = 0;
    document.querySelectorAll('.cart-checkbox:checked').forEach(cb => {
        total += parseFloat(cb.dataset.price) * parseInt(cb.dataset.qty);
    });
    document.getElementById('selectedTotal').textContent = '¥' + total.toFixed(2);
}
document.getElementById('selectAll').addEventListener('change', function() {
    document.querySelectorAll('.cart-checkbox').forEach(cb => { cb.checked = this.checked; });
    updateTotal();
});
document.querySelectorAll('.cart-checkbox').forEach(cb => cb.addEventListener('change', updateTotal));
updateTotal();
</script>
{% endblock %}
```

- [ ] **Step 5: 提交**

```bash
git add apps/orders/ templates/user/cart.html
git commit -m "feat: add shopping cart with select-settlement and stock validation"
```

---

### Task 13: 订单创建与状态管理（用户+管理员）

**Files:**
- Modify: `farm_products/apps/orders/views.py` (追加订单视图)
- Modify: `farm_products/apps/orders/urls.py` (追加路由)
- Create: `farm_products/templates/user/order_create.html`
- Create: `farm_products/templates/user/order_list.html`
- Create: `farm_products/templates/admin/order_list.html`

- [ ] **Step 1: 追加订单视图**

```python
# 追加到 apps/orders/views.py
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from apps.users.decorators import admin_required
from .models import Order, OrderItem

@login_required
def order_create(request):
    if request.user.role != 'user':
        return redirect('home')
    # 获取购物车中选中的项目（简单起见：全部结算）
    cart_items = CartItem.objects.filter(user=request.user).select_related('product')
    if not cart_items:
        messages.warning(request, '购物车为空。')
        return redirect('cart')
    if request.method == 'POST':
        address = request.POST.get('address', '')
        if not address:
            messages.warning(request, '请填写收货地址。')
            return render(request, 'user/order_create.html', {'cart_items': cart_items})
        total = sum(item.product.retail_price * item.quantity for item in cart_items)
        order = Order.objects.create(user=request.user, total_amount=total, address=address)
        for item in cart_items:
            OrderItem.objects.create(
                order=order, product=item.product,
                quantity=item.quantity, unit_price=item.product.retail_price
            )
            # 扣减库存
            item.product.stock -= item.quantity
            item.product.save()
        cart_items.delete()
        messages.success(request, f'订单 #{order.id} 已提交，请完成支付。')
        return redirect('order_detail', pk=order.id)
    return render(request, 'user/order_create.html', {'cart_items': cart_items})

@login_required
def order_list(request):
    if request.user.role == 'admin':
        return redirect('admin_orders')
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product')
    return render(request, 'user/order_list.html', {'orders': orders})

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order.objects.prefetch_related('items__product'), pk=pk)
    if request.user.role != 'admin' and order.user != request.user:
        return redirect('home')
    return render(request, 'user/order_create.html', {'order': order, 'show_detail': True})

# 管理员订单管理
@login_required
@admin_required
def admin_order_list(request):
    orders = Order.objects.select_related('user').prefetch_related('items__product').all()
    return render(request, 'admin/order_list.html', {'orders': orders})

@login_required
@admin_required
def admin_order_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    new_status = request.GET.get('status', '')
    valid_transitions = {
        'pending': ['paid', 'cancelled'],
        'paid': ['shipping', 'cancelled'],
        'shipping': ['shipped'],
        'shipped': ['completed'],
    }
    if new_status in valid_transitions.get(order.status, []):
        order.status = new_status
        now = timezone.now()
        if new_status == 'paid':
            order.paid_at = now
        elif new_status == 'shipped':
            order.shipped_at = now
        elif new_status == 'completed':
            order.completed_at = now
        order.save()
        messages.success(request, f'订单 #{order.id} 状态已更新为"{order.get_status_display()}"。')
    else:
        messages.warning(request, f'不允许从"{order.get_status_display()}"转换为"{new_status}"。')
    return redirect('admin_orders')
```

- [ ] **Step 2: 追加路由**

```python
# 追加到 apps/orders/urls.py
path('orders/', views.order_list, name='order_list'),
path('orders/create/', views.order_create, name='order_create'),
path('orders/<int:pk>/', views.order_detail, name='order_detail'),
path('admin/orders/', views.admin_order_list, name='admin_orders'),
path('admin/orders/<int:pk>/status/', views.admin_order_status, name='admin_order_status'),
```

- [ ] **Step 3: 编写订单模板（确认页/详情页/列表页）**

```html
<!-- templates/user/order_create.html -->
{% extends 'base.html' %}
{% block title %}{{ show_detail|yesno:'订单详情,确认订单' }}{% endblock %}
{% block content %}
<div class="container mt-4">
    {% if show_detail %}
    <h4><i class="bi bi-receipt"></i> 订单 #{{ order.id }}</h4>
    <p>状态：<span class="badge bg-info">{{ order.get_status_display }}</span> |
       下单时间：{{ order.created_at|date:"Y-m-d H:i" }}</p>
    <div class="card"><div class="card-body">
        <table class="table">
            <thead><tr><th>产品</th><th>单价</th><th>数量</th><th>小计</th></tr></thead>
            <tbody>
                {% for item in order.items.all %}
                <tr>
                    <td>{{ item.product.name }}</td>
                    <td>¥{{ item.unit_price }}</td>
                    <td>{{ item.quantity }}</td>
                    <td>¥{{ item.subtotal }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
        <p class="text-end fs-5">总计：<span class="text-danger fw-bold">¥{{ order.total_amount }}</span></p>
        <p>收货地址：{{ order.address }}</p>
    </div></div>
    <a href="{% url 'order_list' %}" class="btn btn-success mt-3">返回订单列表</a>
    {% else %}
    <h4><i class="bi bi-bag-check"></i> 确认订单</h4>
    <div class="card mb-3"><div class="card-body">
        <ul class="list-group">
            {% for item in cart_items %}
            <li class="list-group-item d-flex justify-content-between">
                <span>{{ item.product.name }} x{{ item.quantity }} {{ item.product.unit }}</span>
                <span class="text-danger">¥{{ item.product.retail_price }}</span>
            </li>
            {% endfor %}
        </ul>
    </div></div>
    <div class="card"><div class="card-body">
        <form method="post">
            {% csrf_token %}
            <div class="mb-3"><label class="form-label">收货地址</label><textarea name="address" class="form-control" rows="2" required></textarea></div>
            <button type="submit" class="btn btn-success btn-lg w-100">提交订单</button>
        </form>
    </div></div>
    {% endif %}
</div>
{% endblock %}
```

```html
<!-- templates/user/order_list.html -->
{% extends 'base.html' %}
{% block title %}我的订单{% endblock %}
{% block content %}
<div class="container mt-4">
    <h4><i class="bi bi-list-ul"></i> 我的订单</h4>
    <div class="card"><div class="card-body">
        <table class="table table-hover">
            <thead><tr><th>订单号</th><th>金额</th><th>状态</th><th>下单时间</th><th>操作</th></tr></thead>
            <tbody>
                {% for o in orders %}
                <tr>
                    <td>#{{ o.id }}</td>
                    <td class="text-danger fw-bold">¥{{ o.total_amount }}</td>
                    <td><span class="badge bg-info">{{ o.get_status_display }}</span></td>
                    <td>{{ o.created_at|date:"Y-m-d H:i" }}</td>
                    <td><a href="{% url 'order_detail' o.id %}" class="btn btn-sm btn-outline-primary">查看</a></td>
                </tr>
                {% empty %}
                <tr><td colspan="5" class="text-center text-muted">暂无订单</td></tr>
                {% endfor %}
            </tbody>
        </table>
    </div></div>
</div>
{% endblock %}
```

```html
<!-- templates/admin/order_list.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}订单管理{% endblock %}
{% block admin_content %}
<h4><i class="bi bi-receipt"></i> 订单管理</h4>
<div class="card"><div class="card-body">
    <table class="table table-hover">
        <thead><tr><th>ID</th><th>用户</th><th>金额</th><th>状态</th><th>收货地址</th><th>下单时间</th><th>操作</th></tr></thead>
        <tbody>
            {% for o in orders %}
            <tr>
                <td>#{{ o.id }}</td>
                <td>{{ o.user.username }}</td>
                <td class="text-danger fw-bold">¥{{ o.total_amount }}</td>
                <td><span class="badge bg-info">{{ o.get_status_display }}</span></td>
                <td>{{ o.address|truncatechars:20 }}</td>
                <td>{{ o.created_at|date:"m-d H:i" }}</td>
                <td>
                    {% if o.status == 'pending' %}
                    <a href="{% url 'admin_order_status' o.id %}?status=paid" class="btn btn-sm btn-success">确认支付</a>
                    <a href="{% url 'admin_order_status' o.id %}?status=cancelled" class="btn btn-sm btn-danger">取消</a>
                    {% elif o.status == 'paid' %}
                    <a href="{% url 'admin_order_status' o.id %}?status=shipping" class="btn btn-sm btn-warning">准备发货</a>
                    {% elif o.status == 'shipping' %}
                    <a href="{% url 'admin_order_status' o.id %}?status=shipped" class="btn btn-sm btn-primary">已发货</a>
                    {% elif o.status == 'shipped' %}
                    <a href="{% url 'admin_order_status' o.id %}?status=completed" class="btn btn-sm btn-success">确认完成</a>
                    {% endif %}
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</div></div>
{% endblock %}
```

- [ ] **Step 4: 提交**

```bash
git add apps/orders/ templates/user/ templates/admin/
git commit -m "feat: add order creation and admin order status management"
```

---

## Phase 5: 价格模块（prices app）

### Task 14: Prices 模型 + CRUD

**Files:**
- Create: `farm_products/apps/prices/__init__.py`
- Create: `farm_products/apps/prices/models.py`
- Create: `farm_products/apps/prices/views.py`
- Create: `farm_products/apps/prices/urls.py`
- Create: `farm_products/apps/prices/forms.py`
- Create: `farm_products/templates/admin/price_list.html`

- [ ] **Step 1: 创建 prices app**

```bash
cd d:\wfjsx1\farm_products
python manage.py startapp prices apps/prices
```
注册到 `settings.py`: `'apps.prices'`。

- [ ] **Step 2: 编写 Price 模型**

```python
# apps/prices/models.py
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
```

- [ ] **Step 3: 编写表单**

```python
# apps/prices/forms.py
from django import forms
from .models import Price

class PriceForm(forms.ModelForm):
    class Meta:
        model = Price
        fields = ['product', 'record_date', 'market_price', 'wholesale_price', 'retail_price', 'remark']
        labels = {
            'product': '农产品', 'record_date': '记录日期',
            'market_price': '市场价格（元）', 'wholesale_price': '批发价格（元）',
            'retail_price': '零售价格（元）', 'remark': '备注',
        }
        widgets = {
            'product': forms.Select(attrs={'class': 'form-select'}),
            'record_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'market_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'wholesale_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'retail_price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'remark': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
```

- [ ] **Step 4: 编写视图**

```python
# apps/prices/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.users.decorators import admin_required
from apps.products.models import Product
from .models import Price
from .forms import PriceForm

@login_required
@admin_required
def price_list(request):
    prices = Price.objects.select_related('product').all()
    product_id = request.GET.get('product', '')
    if product_id:
        prices = prices.filter(product_id=product_id)
    products = Product.objects.filter(is_listed=True)
    selected_product = int(product_id) if product_id else None
    return render(request, 'admin/price_list.html', {
        'prices': prices, 'products': products, 'selected_product': selected_product,
    })

@login_required
@admin_required
def price_create(request):
    if request.method == 'POST':
        form = PriceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '价格数据添加成功。')
            return redirect('admin_prices')
    else:
        form = PriceForm()
    return render(request, 'admin/price_list.html', {
        'prices': Price.objects.select_related('product').all(),
        'products': Product.objects.filter(is_listed=True), 'form': form,
    })

@login_required
@admin_required
def price_delete(request, pk):
    price = get_object_or_404(Price, pk=pk)
    price.delete()
    messages.success(request, '价格记录已删除。')
    return redirect('admin_prices')
```

- [ ] **Step 5: 编写路由**

```python
# apps/prices/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('admin/prices/', views.price_list, name='admin_prices'),
    path('admin/prices/create/', views.price_create, name='price_create'),
    path('admin/prices/<int:pk>/delete/', views.price_delete, name='price_delete'),
]
```

注册到根路由：`path('', include('apps.prices.urls'))`。

- [ ] **Step 6: 编写价格管理模板**

```html
<!-- templates/admin/price_list.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}价格管理{% endblock %}
{% block admin_content %}
<div class="d-flex justify-content-between align-items-center mb-3">
    <h4><i class="bi bi-graph-up"></i> 价格管理</h4>
    <button class="btn btn-success" data-bs-toggle="modal" data-bs-target="#priceModal">
        <i class="bi bi-plus-lg"></i> 录入价格
    </button>
</div>
<div class="card mb-3"><div class="card-body">
    <form method="get" class="row g-2">
        <div class="col-md-4">
            <select name="product" class="form-select">
                <option value="">全部农产品</option>
                {% for p in products %}
                <option value="{{ p.id }}" {% if selected_product == p.id %}selected{% endif %}>{{ p.name }}</option>
                {% endfor %}
            </select>
        </div>
        <div class="col-auto"><button type="submit" class="btn btn-outline-success">筛选</button></div>
    </form>
</div></div>
<div class="card"><div class="card-body">
    <table class="table table-hover">
        <thead><tr><th>ID</th><th>农产品</th><th>日期</th><th>市场价</th><th>批发价</th><th>零售价</th><th>操作</th></tr></thead>
        <tbody>
            {% for p in prices %}
            <tr>
                <td>{{ p.id }}</td>
                <td>{{ p.product.name }}</td>
                <td>{{ p.record_date|date:"Y-m-d" }}</td>
                <td>¥{{ p.market_price|default:'-' }}</td>
                <td>¥{{ p.wholesale_price|default:'-' }}</td>
                <td>¥{{ p.retail_price|default:'-' }}</td>
                <td><a href="{% url 'price_delete' p.id %}" class="btn btn-sm btn-outline-danger" onclick="return confirm('确定删除？')">删除</a></td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</div></div>

<div class="modal fade" id="priceModal" tabindex="-1"><div class="modal-dialog"><div class="modal-content">
    <form method="post" action="{% url 'price_create' %}">
        {% csrf_token %}
        <div class="modal-header"><h5 class="modal-title">录入价格数据</h5><button type="button" class="btn-close" data-bs-dismiss="modal"></button></div>
        <div class="modal-body">{{ form.as_p }}</div>
        <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">取消</button>
            <button type="submit" class="btn btn-success">保存</button>
        </div>
    </form>
</div></div></div>
{% endblock %}
```

- [ ] **Step 7: 执行 migration 并提交**

```bash
python manage.py makemigrations prices
python manage.py migrate
git add apps/prices/ templates/admin/price_list.html
git commit -m "feat: add Price model and CRUD with filter"
```

---

## Phase 6: 数据可视化（dashboard app）

### Task 15: Dashboard 统计 API

**Files:**
- Create: `farm_products/apps/dashboard/__init__.py`
- Create: `farm_products/apps/dashboard/views.py`
- Create: `farm_products/apps/dashboard/urls.py`
- Create: `farm_products/apps/dashboard/services.py`

- [ ] **Step 1: 创建 dashboard app**

```bash
cd d:\wfjsx1\farm_products
python manage.py startapp dashboard apps/dashboard
```
注册到 `settings.py`: `'apps.dashboard'`。

- [ ] **Step 2: 编写统计服务**

```python
# apps/dashboard/services.py
from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from apps.products.models import Product, Category, Origin
from apps.orders.models import Order, OrderItem
from apps.prices.models import Price
import json

def get_category_pie():
    """农产品类别占比"""
    data = Category.objects.filter(status='active').annotate(count=Count('products'))
    return [{'name': c.name, 'value': c.count} for c in data if c.count > 0]

def get_sales_ranking():
    """农产品销量排行"""
    data = OrderItem.objects.values('product__name').annotate(
        total_qty=Sum('quantity')
    ).order_by('-total_qty')[:10]
    return [{'name': d['product__name'], 'value': d['total_qty']} for d in data]

def get_price_trend(product_id):
    """价格趋势（12个月）"""
    prices = Price.objects.filter(product_id=product_id).order_by('record_date')[:12]
    dates = [p.record_date.strftime('%Y-%m') for p in prices]
    retail = [float(p.retail_price) if p.retail_price else None for p in prices]
    market = [float(p.market_price) if p.market_price else None for p in prices]
    wholesale = [float(p.wholesale_price) if p.wholesale_price else None for p in prices]
    return {'dates': dates, 'retail': retail, 'market': market, 'wholesale': wholesale}

def get_origin_distribution():
    """产地分布"""
    data = Origin.objects.annotate(count=Count('products'))
    return [{'name': f'{o.province} {o.district}', 'value': o.count} for o in data if o.count > 0]

def get_monthly_sales():
    """月度销售额"""
    data = Order.objects.filter(status__in=['paid', 'shipping', 'shipped', 'completed']).annotate(
        month=TruncMonth('created_at')
    ).values('month').annotate(total=Sum('total_amount')).order_by('month')
    return [{'month': d['month'].strftime('%Y-%m'), 'value': float(d['total'])} for d in data]

def get_china_map():
    """中国地图省份分布"""
    data = Origin.objects.values('province').annotate(count=Count('products'))
    return [{'name': d['province'], 'value': d['count']} for d in data]
```

- [ ] **Step 3: 编写 API 视图**

```python
# apps/dashboard/views.py
from django.http import JsonResponse
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.users.decorators import admin_required
from . import services

@login_required
@admin_required
def dashboard_view(request):
    return render(request, 'admin/dashboard.html')

@login_required
@admin_required
def api_category_pie(request):
    return JsonResponse({'data': services.get_category_pie()})

@login_required
@admin_required
def api_sales_ranking(request):
    return JsonResponse({'data': services.get_sales_ranking()})

@login_required
@admin_required
def api_price_trend(request):
    product_id = request.GET.get('product_id', 1)
    return JsonResponse({'data': services.get_price_trend(product_id)})

@login_required
@admin_required
def api_origin_distribution(request):
    return JsonResponse({'data': services.get_origin_distribution()})

@login_required
@admin_required
def api_monthly_sales(request):
    return JsonResponse({'data': services.get_monthly_sales()})

@login_required
@admin_required
def api_china_map(request):
    return JsonResponse({'data': services.get_china_map()})
```

- [ ] **Step 4: 编写路由**

```python
# apps/dashboard/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('admin/dashboard/', views.dashboard_view, name='admin_dashboard'),
    path('admin/dashboard/api/category-pie', views.api_category_pie, name='api_category_pie'),
    path('admin/dashboard/api/sales-ranking', views.api_sales_ranking, name='api_sales_ranking'),
    path('admin/dashboard/api/price-trend', views.api_price_trend, name='api_price_trend'),
    path('admin/dashboard/api/origin-distribution', views.api_origin_distribution, name='api_origin_distribution'),
    path('admin/dashboard/api/monthly-sales', views.api_monthly_sales, name='api_monthly_sales'),
    path('admin/dashboard/api/china-map', views.api_china_map, name='api_china_map'),
]
```

注册到根路由：`path('', include('apps.dashboard.urls'))`。

- [ ] **Step 5: 提交**

```bash
git add apps/dashboard/
git commit -m "feat: add dashboard statistics API services"
```

---

### Task 16: ECharts 可视化看板 + 中国地图

**Files:**
- Create: `farm_products/templates/admin/dashboard.html`
- Create: `farm_products/static/js/charts.js`
- Create: `farm_products/static/china.json` (需下载 ECharts 官方 GeoJSON)
- Modify: `farm_products/farm_products/settings.py` (追加 STATIC file serving note)

- [ ] **Step 1: 下载 china.json**

```bash
curl -o farm_products/static/china.json https://geo.datav.aliyun.com/areas_v3/bound/100000_full.json
```

- [ ] **Step 2: 编写 ECharts 图表脚本 charts.js**

```javascript
// static/js/charts.js
// 省份名称映射（ECharts GeoJSON 名称 → 数据库省份名）
const provinceMap = {
    '江西省': '江西省', '山东省': '山东省', '浙江省': '浙江省',
    '新疆维吾尔自治区': '新疆', '北京市': '北京', '上海市': '上海',
};

// 1. 分类占比饼图
async function initCategoryPie() {
    const res = await fetch('/admin/dashboard/api/category-pie');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('categoryPie'));
    chart.setOption({
        title: {text: '农产品类别占比', left: 'center'},
        tooltip: {trigger: 'item', formatter: '{b}: {c}种 ({d}%)'},
        series: [{
            type: 'pie', radius: ['40%', '70%'],
            label: {formatter: '{b}\n{d}%'},
            data: data, emphasis: {itemStyle: {shadowBlur: 10}},
            itemStyle: {
                color: params => ['#27ae60','#2ecc71','#3498db','#f39c12','#e74c3c','#9b59b6','#1abc9c','#e67e22'][params.dataIndex]
            }
        }]
    });
}

// 2. 销量排行柱状图
async function initSalesRanking() {
    const res = await fetch('/admin/dashboard/api/sales-ranking');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('salesRanking'));
    chart.setOption({
        title: {text: '农产品销量排行', left: 'center'},
        tooltip: {trigger: 'axis'},
        xAxis: {type: 'value', name: '销量'},
        yAxis: {type: 'category', data: data.map(d => d.name).reverse(), axisLabel: {fontSize: 11}},
        series: [{
            type: 'bar', data: data.map(d => d.value).reverse(),
            itemStyle: {color: '#27ae60', borderRadius: [0, 4, 4, 0]},
            label: {show: true, position: 'right'},
        }]
    });
}

// 3. 价格趋势折线图
async function initPriceTrend(productId = 1) {
    const res = await fetch('/admin/dashboard/api/price-trend?product_id=' + productId);
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('priceTrend'));
    chart.setOption({
        title: {text: '价格趋势（含预测）', left: 'center'},
        tooltip: {trigger: 'axis'},
        legend: {data: ['零售价', '市场价', '批发价', '预测零售价'], bottom: 0},
        xAxis: {type: 'category', data: data.dates},
        yAxis: {type: 'value', name: '元'},
        series: [
            {name: '零售价', type: 'line', data: data.retail, smooth: true, lineStyle: {width: 2}},
            {name: '市场价', type: 'line', data: data.market, smooth: true},
            {name: '批发价', type: 'line', data: data.wholesale, smooth: true},
        ]
    });
}

// 4. 产地分布
async function initOriginDistribution() {
    const res = await fetch('/admin/dashboard/api/origin-distribution');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('originDistribution'));
    chart.setOption({
        title: {text: '产地分布统计', left: 'center'},
        tooltip: {trigger: 'axis'},
        xAxis: {type: 'category', data: data.map(d => d.name), axisLabel: {rotate: 30, fontSize: 10}},
        yAxis: {type: 'value'},
        series: [{type: 'bar', data: data.map(d => d.value), itemStyle: {color: '#3498db', borderRadius: [4,4,0,0]}}]
    });
}

// 5. 月度销售额
async function initMonthlySales() {
    const res = await fetch('/admin/dashboard/api/monthly-sales');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('monthlySales'));
    chart.setOption({
        title: {text: '月度销售额', left: 'center'},
        tooltip: {trigger: 'axis'},
        xAxis: {type: 'category', data: data.map(d => d.month)},
        yAxis: {type: 'value', name: '元'},
        series: [{
            type: 'line', data: data.map(d => d.value), smooth: true,
            areaStyle: {color: 'rgba(39,174,96,0.15)'},
            itemStyle: {color: '#27ae60'},
        }]
    });
}

// 6. 中国地图（加分项A）
let chinaGeoJSON = null;
async function loadChinaMap() {
    const res = await fetch('/static/china.json');
    chinaGeoJSON = await res.json();
    echarts.registerMap('china', chinaGeoJSON);
}
async function initChinaMap() {
    if (!chinaGeoJSON) await loadChinaMap();
    const res = await fetch('/admin/dashboard/api/china-map');
    const {data} = await res.json();
    const chart = echarts.init(document.getElementById('chinaMap'));
    chart.setOption({
        title: {text: '全国农产品分布', left: 'center'},
        tooltip: {trigger: 'item', formatter: '{b}: {c} 种'},
        visualMap: {
            min: 0, max: Math.max(...data.map(d => d.value), 1),
            inRange: {color: ['#e8f5e9', '#a5d6a7', '#4caf50', '#2e7d32']},
            text: ['多', '少'],
        },
        series: [{
            type: 'map', map: 'china', roam: false,
            label: {show: true, fontSize: 8},
            data: data,
            emphasis: {label: {show: true, fontSize: 14}}
        }]
    });
    chart.on('click', function(params) {
        if (params.data && params.data.value > 0) {
            Swal.fire({title: params.name, text: `农产品数量: ${params.data.value} 种`, icon: 'info'});
        }
    });
}

// 初始化所有图表
document.addEventListener('DOMContentLoaded', function() {
    if (document.getElementById('categoryPie')) {
        initCategoryPie();
        initSalesRanking();
        initPriceTrend(1);
        initOriginDistribution();
        initMonthlySales();
        initChinaMap();
    }
});
```

- [ ] **Step 3: 编写可视化看板模板**

```html
<!-- templates/admin/dashboard.html -->
{% extends 'admin/base_admin.html' %}
{% block title %}数据可视化{% endblock %}
{% block admin_content %}
<h4 class="mb-3"><i class="bi bi-bar-chart-line"></i> 数据可视化看板</h4>

<div class="row g-3 mb-3" id="statCards">
    <div class="col-md-3"><div class="stat-card"><h6 class="text-muted">总产品数</h6><h3 class="text-success" id="totalProducts">-</h3></div></div>
    <div class="col-md-3"><div class="stat-card"><h6 class="text-muted">总订单数</h6><h3 class="text-success" id="totalOrders">-</h3></div></div>
    <div class="col-md-3"><div class="stat-card"><h6 class="text-muted">总分类数</h6><h3 class="text-success" id="totalCategories">-</h3></div></div>
    <div class="col-md-3"><div class="stat-card"><h6 class="text-muted">总产地数</h6><h3 class="text-success" id="totalOrigins">-</h3></div></div>
</div>

<div class="row g-3">
    <div class="col-md-6"><div class="card"><div class="card-body"><div id="categoryPie" style="height:350px;"></div></div></div></div>
    <div class="col-md-6"><div class="card"><div class="card-body"><div id="salesRanking" style="height:350px;"></div></div></div></div>
    <div class="col-md-6"><div class="card"><div class="card-body"><div id="priceTrend" style="height:350px;"></div></div></div></div>
    <div class="col-md-6"><div class="card"><div class="card-body"><div id="originDistribution" style="height:350px;"></div></div></div></div>
    <div class="col-md-6"><div class="card"><div class="card-body"><div id="monthlySales" style="height:350px;"></div></div></div></div>
    <div class="col-md-6"><div class="card"><div class="card-body"><div id="chinaMap" style="height:400px;"></div></div></div></div>
</div>
{% endblock %}
{% block extra_js %}
<script src="https://cdn.jsdelivr.net/npm/echarts@5.4.3/dist/echarts.min.js"></script>
{% load static %}
<script src="{% static 'js/charts.js' %}"></script>
{% endblock %}
```

- [ ] **Step 4: 提交**

```bash
git add apps/dashboard/ templates/admin/dashboard.html static/js/ static/china.json
git commit -m "feat: add ECharts dashboard with 5 charts and China map"
```

---

### Task 17: 价格预测功能（加分项 D）

**Files:**
- Create: `farm_products/apps/prices/services.py`
- Modify: `farm_products/apps/dashboard/views.py` (追加预测 API)
- Modify: `farm_products/apps/dashboard/urls.py` (追加路由)
- Modify: `farm_products/static/js/charts.js` (追加预测曲线)

- [ ] **Step 1: 编写价格预测服务**

```python
# apps/prices/services.py
import numpy as np
from sklearn.linear_model import LinearRegression
from .models import Price

def predict_price(product_id, future_months=3):
    """
    线性回归预测未来价格
    输入：最近 12 条价格记录的零售价格
    输出：未来 future_months 个月的预测价格
    """
    prices = Price.objects.filter(
        product_id=product_id, retail_price__isnull=False
    ).order_by('record_date')[:12]

    if len(prices) < 6:
        return None  # 数据不足，无法预测

    y = np.array([float(p.retail_price) for p in prices]).reshape(-1, 1)
    x = np.array(range(1, len(y) + 1)).reshape(-1, 1)

    model = LinearRegression()
    model.fit(x, y)

    future_x = np.array(range(len(y) + 1, len(y) + future_months + 1)).reshape(-1, 1)
    future_y = model.predict(future_x)

    return {
        'months': ['预测' + str(i + 1) for i in range(future_months)],
        'values': [float(v[0]) for v in future_y],
        'slope': float(model.coef_[0][0]),
        'intercept': float(model.intercept_[0]),
    }
```

- [ ] **Step 2: 追加预测 API**

在 `apps/dashboard/views.py` 末尾追加：

```python
from apps.prices.services import predict_price

@login_required
@admin_required
def api_price_predict(request):
    product_id = request.GET.get('product_id', 1)
    result = predict_price(product_id)
    return JsonResponse({'data': result})
```

- [ ] **Step 3: 追加路由**

```python
path('admin/dashboard/api/price-predict', views.api_price_predict, name='api_price_predict'),
```

- [ ] **Step 4: 更新 charts.js，在价格趋势图中加入预测曲线**

修改 `initPriceTrend` 函数，在末尾追加 fetch 预测数据的逻辑：

```javascript
// 修改 initPriceTrend 函数底部，追加预测数据
const predRes = await fetch('/admin/dashboard/api/price-predict?product_id=' + productId);
const predData = await predRes.json();
if (predData.data) {
    const allDates = [...data.dates, ...predData.data.months];
    const predValues = [...new Array(data.dates.length).fill(null), ...predData.data.values];
    chart.setOption({
        xAxis: {data: allDates},
        series: [
            {name: '零售价', type: 'line', data: data.retail, smooth: true, lineStyle: {width: 2}},
            {name: '市场价', type: 'line', data: data.market, smooth: true},
            {name: '批发价', type: 'line', data: data.wholesale, smooth: true},
            {
                name: '预测零售价', type: 'line', data: predValues, smooth: true,
                lineStyle: {type: 'dashed', color: '#e74c3c', width: 2},
                itemStyle: {color: '#e74c3c'},
            }
        ]
    });
}
```

- [ ] **Step 5: 提交**

```bash
git add apps/prices/services.py apps/dashboard/ static/js/charts.js
git commit -m "feat: add linear regression price prediction"
```

---

## Phase 7: 数据初始化与收尾

### Task 18: 种子数据脚本

**Files:**
- Create: `farm_products/fixtures/initial_data.json`

- [ ] **Step 1: 通过 Django shell 生成 seed data 命令**

编写一个管理命令而不是 fixtures，更方便：

```bash
# 通过 Django management command 或 shell 脚本插入种子数据
python manage.py shell
```

在 shell 中执行（或用 `python manage.py shell < seed.py`）：

```python
from apps.users.models import User
from apps.products.models import Category, Origin, Product
from apps.prices.models import Price
from datetime import date, timedelta
import random

# 1. 创建管理员
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@farm.com', 'admin123', role='admin', real_name='系统管理员')

# 2. 创建测试用户
if not User.objects.filter(username='testuser').exists():
    User.objects.create_user('testuser', 'test@farm.com', 'test123', role='user', real_name='测试用户')

# 3. 创建 8 个分类
categories = ['水果类', '蔬菜类', '粮油类', '水产类', '畜禽类', '茶叶类', '干货类', '其他']
cat_objs = {}
for name in categories:
    obj, _ = Category.objects.get_or_create(name=name, defaults={'description': f'{name}农产品'})
    cat_objs[name] = obj

# 4. 创建 10 个产地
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
    obj, _ = Origin.objects.get_or_create(province=prov, city=city, district=dist,
                                          defaults={'specialty': spec})
    origin_objs[f'{prov}-{dist}'] = obj

# 5. 创建 15 个农产品
products_data = [
    ('赣南脐橙', '水果类', '江西省-信丰县', 8.5, 500, '斤'),
    ('南丰蜜桔', '水果类', '江西省-信丰县', 6.0, 400, '斤'),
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
]
product_objs = []
for name, cat, orig_key, price, stock, unit in products_data:
    obj, _ = Product.objects.get_or_create(name=name, defaults={
        'category': cat_objs[cat],
        'origin': origin_objs[orig_key],
        'retail_price': price,
        'stock': stock,
        'unit': unit,
        'is_listed': True,
    })
    product_objs.append(obj)

# 6. 为每种农产品创建 12 个月价格记录
for product in product_objs:
    base_price = float(product.retail_price)
    for month_offset in range(12):
        record_date = date(2025, 7, 1) + timedelta(days=month_offset * 30)
        # 模拟价格波动 ±15%
        market = round(base_price * random.uniform(0.7, 0.95), 2)
        wholesale = round(base_price * random.uniform(0.8, 0.98), 2)
        retail = round(base_price * random.uniform(0.9, 1.1), 2)
        Price.objects.get_or_create(
            product=product, record_date=record_date.replace(day=1),
            defaults={'market_price': market, 'wholesale_price': wholesale, 'retail_price': retail}
        )

print('Seed data created successfully!')
```

此脚本作为 `fixtures/seed_data.py` 保存。

- [ ] **Step 2: 提交**

```bash
git add farm_products/fixtures/
git commit -m "feat: add seed data script with 8 categories, 10 origins, 15 products, 12-month prices"
```

---

### Task 19: README + requirements.txt

**Files:**
- Create: `farm_products/README.md`
- Modify: `farm_products/requirements.txt`

- [ ] **Step 1: requirements.txt 完整内容**

```
django>=4.2,<5.0
mysqlclient>=2.2
pillow>=10.0
scikit-learn>=1.3
numpy>=1.24
```

- [ ] **Step 2: README.md**

```markdown
# 农产品信息管理与数据可视化平台

基于 Django 的农产品信息管理与数据可视化全栈 Web 平台。

## 技术栈

- 后端：Django 4.x + Django ORM
- 数据库：MySQL 8.x
- 前端：Bootstrap 5 + ECharts 5 + SweetAlert2
- Python 3.10+

## 快速启动

### 1. 环境准备

```bash
python -m venv venv
source venv/Scripts/activate  # Windows
pip install -r requirements.txt
```

### 2. 创建数据库

```sql
CREATE DATABASE farm_products_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. 修改 farm_products/settings.py 中的数据库密码

### 4. 执行迁移

```bash
python manage.py migrate
```

### 5. 导入种子数据

```bash
python manage.py shell < fixtures/seed_data.py
```

### 6. 启动开发服务器

```bash
python manage.py runserver
```

### 7. 访问

- 前台：http://localhost:8000/
- 后台：http://localhost:8000/admin/
- 管理员：admin / admin123
- 测试用户：testuser / test123

## 项目结构

- `apps/users/` — 用户认证与权限管理
- `apps/products/` — 分类、农产品、产地管理
- `apps/orders/` — 购物车与订单
- `apps/prices/` — 价格数据与预测
- `apps/dashboard/` — 数据统计 API 与可视化
```

- [ ] **Step 3: 最终提交**

```bash
git add README.md requirements.txt farm_products/fixtures/
git commit -m "docs: add README and requirements.txt"
```

---

## 实施顺序总结

| Phase | Tasks | 内容 | 依赖 |
|-------|-------|------|------|
| 1 | Task 1 | 项目初始化 | — |
| 2 | Tasks 2-5 | 用户模块 | Task 1 |
| 3 | Tasks 6-10 | 产品模块 | Task 5 |
| 4 | Tasks 11-13 | 订单模块 | Task 10 |
| 5 | Task 14 | 价格模块 | Task 8 |
| 6 | Tasks 15-17 | 可视化+预测 | Tasks 10,13,14 |
| 7 | Tasks 18-19 | 种子数据+收尾 | 全部 |
