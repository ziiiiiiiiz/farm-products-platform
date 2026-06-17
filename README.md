# 🌾 农产品信息管理与数据可视化平台

基于 Django 全栈 + ECharts 数据可视化 + DeepSeek AI 智能客服的农产品电商与数据分析平台。大学实训/毕设项目。

**线上演示**：https://farm.ziiiii.xyz

---

## ✨ 功能亮点

<table>
<tr>
<td width="50%">

### 🛒 电商交易
- 产品浏览：搜索、分类筛选、产地标签
- 产品详情：价格、产地、库存、加购
- 购物车：数量调整、批量结算
- 订单系统：6 状态流转（待支付→已支付→待发货→已发货→已完成/已取消）

### 🤖 AI 智能客服
- DeepSeek 大模型驱动的悬浮聊天窗口
- 农产品选购建议、平台功能引导
- System Prompt 角色边界控制

</td>
<td width="50%">

### 📊 数据可视化
- 6 种 ECharts 图表：饼图、柱状图、折线图、面积图
- 中国地图：省份产品分布，6 级绿色渐变
- sklearn 线性回归价格预测
- 5 大数据卡片一目了然

### 🔐 双角色系统
- **普通用户**：浏览、购买、订单查询
- **管理员**：后台 CRUD + 数据大屏
- 自定义装饰器权限控制

</td>
</tr>
</table>

---

## 🛠 技术栈

| 层级 | 技术 | 说明 |
|------|------|------|
| 后端框架 | Django 4.2 | MTV 模式，ORM 全托管 |
| 数据库 | MySQL 8.0 | 8 张业务表，utf8mb4 |
| 前端样式 | 自研 CSS 600+ 行 | Material Design 3 风格，零框架依赖 |
| 图表可视化 | ECharts 5 | 6 图表 + 中国地图 + 价格预测 |
| AI 客服 | DeepSeek API | deepseek-chat，System Prompt 工程 |
| 机器学习 | scikit-learn | LinearRegression 价格预测 |
| 部署 | Nginx + Gunicorn | Ubuntu 22.04，systemd 管理 |
| 弹窗提示 | SweetAlert2 | 删除确认、地图交互 |

---

## 📦 项目结构

```
farm_products/                    # Django 项目配置
├── settings.py                   # 数据库/静态文件/国际化
└── urls.py                       # 总路由（5个App）

apps/
├── users/                        # 用户模块
│   ├── models.py                 → 自定义 User（role/status）
│   ├── decorators.py             → @admin_required
│   └── views.py                  → 登录/注册

├── products/                     # 产品模块
│   ├── models.py                 → Category / Origin / Product
│   ├── views.py                  → 首页/详情/后台CRUD
│   └── management/commands/
│       ├── seed_data.py          → 一键初始化全部数据
│       ├── generate_images.py    → Pillow 生成产品图
│       └── fetch_images.py       → icrawler 爬真实图片

├── orders/                       # 订单模块
│   ├── models.py                 → Order / OrderItem / CartItem
│   ├── views.py                  → 购物车/下单/状态流转
│   └── management/commands/
│       └── sample_orders.py      → 生成50条模拟订单

├── prices/                       # 价格模块
│   ├── models.py                 → Price（市场/批发/零售）
│   └── services.py               → sklearn 价格预测

└── dashboard/                    # 可视化 + AI 模块
    ├── views.py                  → 仪表盘 + 7 个数据 API
    ├── services.py               → 统计聚合函数
    ├── chat_api.py               → DeepSeek 客服代理
    └── urls.py

templates/
├── base.html                     # 全局布局（导航/页脚/客服悬浮窗）
├── user/                         # 前台：首页/详情/购物车/订单
├── admin/                        # 后台：仪表盘/CRUD 页面
└── registration/                 # 登录/注册

static/
├── css/style.css                 # 600+ 行自研 MD3 CSS
├── js/charts.js                  # 6 个 ECharts 图表
└── js/main.js                    # 工具函数

docs/                             # 文档
├── 核心代码说明.md
└── 实训文档

init.sql                          # 完整数据库建表 SQL
deploy/                           # 生产部署文件
```

---

## 🚀 快速启动

### 1. 克隆项目

```bash
git clone https://github.com/ziiiiiiiiz/farm-products-platform.git
cd farm-products-platform
```

### 2. 创建虚拟环境

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 3. 配置数据库

编辑 `farm_products/settings.py`，修改 `DATABASES` 中的数据库密码（默认走环境变量 `DB_PASSWORD`）：

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'farm_products_db',
        'USER': 'root',
        'PASSWORD': os.environ.get('DB_PASSWORD', ''),
        ...
    }
}
```

或使用 `init.sql` 直接建库：

```bash
mysql -u root -p < init.sql
```

### 4. 执行迁移

```bash
python manage.py migrate
```

### 5. 导入种子数据

```bash
python manage.py seed_data
python manage.py sample_orders
```

### 6. 启动服务

```bash
python manage.py runserver
```

### 7. 访问

| 页面 | 地址 | 账号 |
|------|------|------|
| 前台首页 | http://localhost:8000/ | — |
| 后台仪表盘 | http://localhost:8000/admin/dashboard/ | admin / admin123 |
| 测试用户 | — | testuser / test123 |

---

## 📊 数据库设计

8 张业务表，17 张总表（含 Django 框架表）：

```
users ──1:N──→ orders ──1:N──→ order_items ──N:1──→ products ──N:1──→ categories
  │               │                                    │
  │               │                                    └── N:1 → origins
  │               │                                    │
  └──1:N──→ cart_items ──N:1──────────────────────────┘
                                               └── 1:N → prices（时序）
```

| 表 | 记录数 | 说明 |
|----|--------|------|
| users | 2 | admin + testuser |
| categories | 8 | 水果/蔬菜/粮油/水产/畜禽/茶叶/干货/其他 |
| origins | 20 | 14 个省份 |
| products | 30 | 特色农产品 |
| prices | 540 | 30×18 月带趋势数据 |
| orders | 50 | 12 个月分布 |
| order_items | ~150 | 每单 2-4 个商品 |
| cart_items | 动态 | 用户购物车 |

完整建表 SQL 见 [init.sql](init.sql)。

---

## 🔑 环境变量

生产环境需设置以下环境变量（代码中不包含真实值）：

| 变量 | 说明 |
|------|------|
| `SECRET_KEY` | Django 密钥 |
| `DEBUG` | 调试模式（`True`/`False`） |
| `ALLOWED_HOSTS` | 允许域名（逗号分隔） |
| `DB_PASSWORD` | MySQL 密码 |
| `DEEPSEEK_API_KEY` | DeepSeek API 密钥 |

---

## 📄 许可证

MIT License — 仅供学习交流使用。
