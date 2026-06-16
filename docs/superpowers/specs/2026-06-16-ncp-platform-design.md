# 农产品信息管理与数据可视化平台 — 设计文档

> 基于 [实训需求文档](../../../农产品信息管理与数据可视化平台_实训需求文档.docx)  
> 技术路线：方案二 — Python Web 全栈（Django）  
> 日期：2026-06-16

---

## 一、技术栈

| 层级 | 选型 | 说明 |
|------|------|------|
| 后端框架 | Django 4.x | 自带 ORM、Admin、用户认证、Session |
| 数据库 | MySQL 8.x | 需求文档推荐，团队协作友好 |
| ORM | Django ORM | 内置 |
| 模板引擎 | Django Templates | 配合 Bootstrap 渲染 |
| 前端 UI | Bootstrap 5 | 响应式布局 |
| 图表库 | ECharts 5.x | 含中国地图 GeoJSON |
| 密码加密 | Django PBKDF2 | 自动加盐 |
| 图片处理 | Pillow | JPEG/PNG 校验与缩略图 |

## 二、系统范围

### 角色

- **管理员**：后台数据维护 + 统计可视化
- **普通用户**：前台浏览 + 购物车 + 下单

### 模块（7 个全做）

1. 用户登录与权限管理
2. 农产品分类管理
3. 农产品信息管理
4. 产地信息管理
5. 订单与销售管理
6. 价格数据管理
7. 数据统计与可视化（必做）

### 加分项

| 项 | 内容 | 加分 |
|----|------|------|
| A | ECharts 中国地图展示各省农产品分布 | 3-5 |
| C | 购物车功能完善（库存校验、勾选结算、批量操作） | 2-3 |
| D | 简单线性回归价格预测 | 3-5 |

不做：B 前后端分离、E 云部署、F 演示视频。

## 三、项目结构

```
farm_products/                    # 项目根
├── manage.py
├── farm_products/                # Django 配置包
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py                   # 根路由
│   └── wsgi.py
├── apps/
│   ├── users/                    # 用户认证 + 用户管理
│   ├── products/                 # 分类 + 农产品 + 产地
│   ├── orders/                   # 购物车 + 订单
│   ├── prices/                   # 价格数据 + 预测
│   └── dashboard/                # 统计 API + 可视化
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── uploads/                  # 上传图片
├── templates/
│   ├── base.html                 # 基础模板
│   ├── admin/                    # 后台模板
│   └── user/                     # 前台模板
├── media/                        # Django MEDIA_ROOT
├── requirements.txt
└── README.md
```

### MVC 分层

```
Template (templates/)  →  View (apps/*/views.py)  →  Model (apps/*/models.py)  →  MySQL
```

## 四、数据库设计

### E-R 关系

```
users ─1:N→ orders ─1:N→ order_items ─N:1→ products ─N:1→ categories
                                              │
                                              └N:1→ origins
products ─1:N→ prices
users ─1:N→ cart_items ─N:1→ products
```

### 表清单（8 张表，含 snake_case 字段名）

#### 1. users（用户表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 用户编号 |
| username | VARCHAR(50) | UNIQUE, NOT NULL | 用户名 |
| password | VARCHAR(255) | NOT NULL | 密码（加密） |
| real_name | VARCHAR(50) | | 真实姓名 |
| email | VARCHAR(100) | | 邮箱 |
| phone | VARCHAR(20) | | 手机号 |
| role | VARCHAR(10) | DEFAULT 'user' | admin / user |
| status | VARCHAR(10) | DEFAULT 'active' | active / disabled |
| created_at | DATETIME | AUTO_NOW | 注册时间 |

#### 2. categories（分类表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 分类编号 |
| name | VARCHAR(50) | NOT NULL | 分类名称 |
| description | TEXT | | 分类描述 |
| status | VARCHAR(10) | DEFAULT 'active' | active / disabled |
| created_at | DATETIME | AUTO_NOW | 创建时间 |

预设分类：水果类、蔬菜类、粮油类、水产类、畜禽类、茶叶类、干货类、其他。

#### 3. origins（产地表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 产地编号 |
| province | VARCHAR(30) | NOT NULL | 省份 |
| city | VARCHAR(30) | NOT NULL | 城市 |
| district | VARCHAR(50) | NOT NULL | 地区名称 |
| specialty | VARCHAR(200) | | 特色农产品 |
| description | TEXT | | 产地介绍 |
| created_at | DATETIME | AUTO_NOW | 创建时间 |

预设产地：江西赣州信丰（赣南脐橙）、江西上饶婺源（婺源绿茶）、江西九江庐山（庐山云雾茶）、江西南昌进贤（军山湖大闸蟹）、江西吉安井冈山（井冈山红米）、江西吉安遂川（遂川板鸭）、江西吉安泰和（泰和乌鸡）、山东烟台（烟台苹果）、浙江杭州（西湖龙井）、新疆吐鲁番（吐鲁番葡萄）。

#### 4. products（农产品表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 农产品编号 |
| name | VARCHAR(100) | NOT NULL | 农产品名称 |
| category_id | INT | FK→categories | 所属分类 |
| origin_id | INT | FK→origins | 产地 |
| retail_price | DECIMAL(10,2) | NOT NULL | 零售价格（元） |
| stock | INT | DEFAULT 0 | 库存数量 |
| unit | VARCHAR(20) | | 计量单位（斤/箱/袋） |
| image | VARCHAR(255) | | 图片存储路径 |
| description | TEXT | | 产品描述 |
| is_listed | TINYINT(1) | DEFAULT 1 | 上架=1 / 下架=0 |
| created_at | DATETIME | AUTO_NOW | 创建时间 |
| updated_at | DATETIME | AUTO_NOW | 更新时间 |

#### 5. orders（订单表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 订单编号 |
| user_id | INT | FK→users | 用户编号 |
| total_amount | DECIMAL(10,2) | NOT NULL | 订单总金额 |
| status | VARCHAR(20) | DEFAULT 'pending' | 订单状态 |
| address | TEXT | | 收货地址 |
| created_at | DATETIME | AUTO_NOW | 下单时间 |
| paid_at | DATETIME | | 支付时间 |
| shipped_at | DATETIME | | 发货时间 |
| completed_at | DATETIME | | 完成时间 |

订单状态流转：
```
待支付 → 已支付 → 待发货 → 已发货 → 已完成
  ↓        ↓
  └──→ 已取消 ←──┘
```

#### 6. order_items（订单明细表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 明细编号 |
| order_id | INT | FK→orders | 订单编号 |
| product_id | INT | FK→products | 农产品编号 |
| quantity | INT | NOT NULL | 购买数量 |
| unit_price | DECIMAL(10,2) | NOT NULL | 下单时单价 |

#### 7. prices（价格表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 价格编号 |
| product_id | INT | FK→products | 农产品编号 |
| record_date | DATE | NOT NULL | 记录日期 |
| market_price | DECIMAL(10,2) | | 市场价格 |
| wholesale_price | DECIMAL(10,2) | | 批发价格 |
| retail_price | DECIMAL(10,2) | | 零售价格 |
| remark | TEXT | | 备注 |
| created_at | DATETIME | AUTO_NOW | 录入时间 |

每农产品 12 条以上价格记录，覆盖 12 个月。

#### 8. cart_items（购物车表）

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INT AUTO_INCREMENT | PK | 购物车编号 |
| user_id | INT | FK→users | 用户编号 |
| product_id | INT | FK→products | 农产品编号 |
| quantity | INT | DEFAULT 1 | 数量 |

**命名规范：** 所有表名、字段名统一使用 snake_case 英文小写+下划线。

**安全要求：**
- 密码通过 Django `make_password()` 加密存储
- 对用户输入做 SQL 注入防护（Django ORM 参数化查询）
- 模板中开启 XSS 防护（Django Template 自动转义）

## 五、URL 路由设计

```
/                                   首页（产品浏览）
/accounts/
  /login/                           登录
  /register/                        注册
  /logout/                          退出
/products/
  /                                 产品列表（搜索+分类筛选）
  /<id>/                            产品详情
/cart/
  /                                 购物车
  /add/<product_id>/                加入购物车
  /update/<cart_id>/                修改数量
  /remove/<cart_id>/                移除
/orders/
  /                                 我的订单
  /create/                          提交订单（从购物车生成）
  /<id>/                            订单详情
/admin/                             后台管理首页
  /users/                           用户管理
  /categories/                      分类管理
  /products/                        农产品管理
  /origins/                         产地管理
  /orders/                          订单管理
  /prices/                          价格管理
  /dashboard/                       数据可视化看板
```

### 权限控制

- `@login_required`：所有需要登录的视图
- `@admin_required`（自定义装饰器）：后台 /admin/* 路由
- 未登录访问 → 重定向登录页
- 普通用户访问 /admin/* → HTTP 403

## 六、前端设计

### 整体风格

清新农业风：绿色主色调 `#27ae60`，米白底色 `#f9faf5`。

### 页面清单（14 个核心页面）

**通用（2）**：登录页、注册页

**用户前台（5）**：首页（产品浏览）、产品详情、购物车、订单确认、我的订单

**管理员后台（7）**：管理首页、用户管理、分类管理、农产品管理、产地管理、订单管理、价格管理、数据可视化看板

### UI 交互

| 交互点 | 实现 |
|--------|------|
| 卡片悬停 | CSS transition，浮起阴影 |
| 表格行悬停 | 背景高亮 |
| 模态框 | Bootstrap Modal 渐入动画 |
| 删除确认 | SweetAlert2 |
| 消息提示 | Toast 通知 |
| 表单验证 | Bootstrap 前端 + Django Form 后端 |
| 图片上传预览 | FileReader API |
| 响应式 | Bootstrap 5 Grid，桌面4列→平板3列→手机1列 |

### 前端依赖

Bootstrap 5、Bootstrap Icons、ECharts 5、SweetAlert2。

## 七、数据可视化

### 必须完成（5 种图表）

| 图表 | 类型 | 数据来源 |
|------|------|---------|
| 农产品类别占比 | 饼图/环形图 | categories + products 聚合 |
| 农产品销量排行 | 横向柱状图 | order_items + products 聚合 |
| 农产品价格趋势 | 折线图 | prices 表 12 个月数据 |
| 产地分布统计 | 柱状图/条形图 | origins + products 聚合 |
| 月度销售额 | 折线图/柱状图 | orders 表按月聚合 |

### 统计 API（JSON 格式返回）

| 端点 | 用途 |
|------|------|
| `GET /admin/dashboard/api/category-pie` | 分类占比数据 |
| `GET /admin/dashboard/api/sales-ranking` | 销量排行数据 |
| `GET /admin/dashboard/api/price-trend?product_id=` | 价格趋势数据 |
| `GET /admin/dashboard/api/origin-distribution` | 产地分布数据 |
| `GET /admin/dashboard/api/monthly-sales` | 月度销售额数据 |

### 加分：中国地图（ECharts）

- 加载 `china.json` GeoJSON 注册地图
- API `GET /admin/dashboard/api/china-map` → `[{province, count}]`
- 省份名与 GeoJSON 名称映射
- 热力图按农产品数量深浅着色
- 悬停显示省份+产品数，点击钻取详情

## 八、加分项详细设计

### A. 中国地图可视化

见第七章。GeoJSON 数据使用 ECharts 官方 china.json，省份名称做映射表保证一致。

### C. 购物车完善

- 库存校验：加入购物车时 `if quantity > stock → 提示"库存不足"`
- 勾选结算：购物车每项 checkbox，只结算选中项
- 批量删除：一键删除已选商品
- 价格锁定：order_items.unit_price 记录下单时价格
- 空购物车：插图 + "去逛逛"引导按钮

### D. 价格预测（线性回归）

实现位置：`apps/prices/services.py`

算法：
```
输入：某农产品历史 12 个月零售价 [y1, y2, ..., y12]
x   = [1, 2, 3, ..., 12]
拟合 y = a*x + b
预测 x = [13, 14, 15] 对应的 y 值

使用：scikit-learn LinearRegression 或 numpy.linalg 最小二乘法
```

前端：价格趋势折线图中，历史数据实线、预测数据虚线，颜色区分，标注"基于近 12 个月线性回归预测"。

## 九、数据初始化要求

| 实体 | 最少数量 |
|------|---------|
| 分类 | 8 种 |
| 产地 | 10 个（7个江西 + 3个外省） |
| 农产品 | 15 种 |
| 价格记录 | 每种农产品 ≥ 12 条（覆盖12个月） |
| 管理员账号 | 1 个预置 |

所有初始数据通过 SQL 脚本或 Django Migration + fixtures 提供。

## 十、质量要求

1. **MVC 分层**：apps 内 models / views / templates 职责分离
2. **密码加密**：Django `make_password()` / BCrypt
3. **输入安全**：ORM 参数化防 SQL 注入，模板自动转义防 XSS
4. **数据校验**：Django Form/Model 校验 + 前端 Bootstrap 校验
5. **注释规范**：方法名、变量名语义清晰，关键逻辑加注释
6. **Git 版本管理**：建议开发过程中保留提交记录
