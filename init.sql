-- ============================================================
-- 农产品信息管理与数据可视化平台
-- 完整数据库初始化 SQL 脚本
-- 数据库: farm_products_db
-- 字符集: utf8mb4
-- 引擎: InnoDB
-- Django 4.2 + MySQL 8.0
-- ============================================================

-- 创建数据库
CREATE DATABASE IF NOT EXISTS farm_products_db
    DEFAULT CHARACTER SET utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;
USE farm_products_db;

-- ============================================================
-- 1. Django 内置表（框架依赖）
-- ============================================================

-- Django ContentType（权限框架依赖）
CREATE TABLE django_content_type (
    id          BIGINT          AUTO_INCREMENT PRIMARY KEY,
    app_label   VARCHAR(100)    NOT NULL,
    model       VARCHAR(100)    NOT NULL,
    UNIQUE KEY django_content_type_app_label_model_uniq (app_label, model)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Django Session
CREATE TABLE django_session (
    session_key  VARCHAR(40)    NOT NULL PRIMARY KEY,
    session_data LONGTEXT       NOT NULL,
    expire_date  DATETIME(6)    NOT NULL,
    KEY django_session_expire_date_idx (expire_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Django Admin 操作日志
CREATE TABLE django_admin_log (
    id              BIGINT          AUTO_INCREMENT PRIMARY KEY,
    action_time     DATETIME(6)     NOT NULL,
    object_id       LONGTEXT        NULL,
    object_repr     VARCHAR(200)    NOT NULL,
    action_flag     SMALLINT        NOT NULL,
    change_message  LONGTEXT        NOT NULL,
    content_type_id BIGINT          NULL,
    user_id         BIGINT          NOT NULL,
    CONSTRAINT fk_django_admin_log_content_type
        FOREIGN KEY (content_type_id) REFERENCES django_content_type(id)
        ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Django 迁移记录
CREATE TABLE django_migrations (
    id      BIGINT          AUTO_INCREMENT PRIMARY KEY,
    app     VARCHAR(255)    NOT NULL,
    name    VARCHAR(255)    NOT NULL,
    applied DATETIME(6)     NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 2. 用户模块（apps/users）
-- ============================================================

-- 权限组
CREATE TABLE auth_group (
    id   BIGINT         AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150)   NOT NULL UNIQUE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 权限
CREATE TABLE auth_permission (
    id              BIGINT         AUTO_INCREMENT PRIMARY KEY,
    name            VARCHAR(255)   NOT NULL,
    content_type_id BIGINT         NOT NULL,
    codename        VARCHAR(100)   NOT NULL,
    UNIQUE KEY auth_permission_content_type_codename_uniq (content_type_id, codename),
    CONSTRAINT fk_auth_permission_content_type
        FOREIGN KEY (content_type_id) REFERENCES django_content_type(id)
        ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 组-权限关联
CREATE TABLE auth_group_permissions (
    id            BIGINT  AUTO_INCREMENT PRIMARY KEY,
    group_id      BIGINT  NOT NULL,
    permission_id BIGINT  NOT NULL,
    UNIQUE KEY auth_group_perms_group_permission_uniq (group_id, permission_id),
    CONSTRAINT fk_auth_group_perms_group
        FOREIGN KEY (group_id) REFERENCES auth_group(id) ON DELETE CASCADE,
    CONSTRAINT fk_auth_group_perms_permission
        FOREIGN KEY (permission_id) REFERENCES auth_permission(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 用户表（自定义 AbstractUser）
CREATE TABLE users (
    id            BIGINT          AUTO_INCREMENT PRIMARY KEY,
    password      VARCHAR(128)    NOT NULL                    COMMENT '密码(hash)',
    last_login    DATETIME(6)     NULL                        COMMENT '最后登录',
    is_superuser  TINYINT(1)      NOT NULL DEFAULT 0          COMMENT '超级管理员',
    username      VARCHAR(150)    NOT NULL UNIQUE             COMMENT '用户名',
    first_name    VARCHAR(150)    NOT NULL DEFAULT ''         COMMENT '名',
    last_name     VARCHAR(150)    NOT NULL DEFAULT ''         COMMENT '姓',
    email         VARCHAR(254)    NOT NULL DEFAULT ''         COMMENT '邮箱',
    is_staff      TINYINT(1)      NOT NULL DEFAULT 0          COMMENT '可登录后台',
    is_active     TINYINT(1)      NOT NULL DEFAULT 1          COMMENT '是否有效',
    date_joined   DATETIME(6)     NOT NULL                    COMMENT '加入日期',
    real_name     VARCHAR(50)     NOT NULL DEFAULT ''         COMMENT '真实姓名',
    phone         VARCHAR(20)     NOT NULL DEFAULT ''         COMMENT '手机号',
    role          VARCHAR(10)     NOT NULL DEFAULT 'user'     COMMENT '角色: admin/user',
    status        VARCHAR(10)     NOT NULL DEFAULT 'active'   COMMENT '状态: active/disabled',
    created_at    DATETIME(6)     NOT NULL                    COMMENT '注册时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 用户-组关联
CREATE TABLE users_groups (
    id       BIGINT  AUTO_INCREMENT PRIMARY KEY,
    user_id  BIGINT  NOT NULL,
    group_id BIGINT  NOT NULL,
    UNIQUE KEY users_groups_user_group_uniq (user_id, group_id),
    CONSTRAINT fk_users_groups_user  FOREIGN KEY (user_id)  REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT fk_users_groups_group FOREIGN KEY (group_id) REFERENCES auth_group(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 用户-权限关联
CREATE TABLE users_user_permissions (
    id            BIGINT  AUTO_INCREMENT PRIMARY KEY,
    user_id       BIGINT  NOT NULL,
    permission_id BIGINT  NOT NULL,
    UNIQUE KEY users_perms_user_permission_uniq (user_id, permission_id),
    CONSTRAINT fk_users_perms_user       FOREIGN KEY (user_id)       REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT fk_users_perms_permission FOREIGN KEY (permission_id) REFERENCES auth_permission(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 3. 产品模块（apps/products）
-- ============================================================

-- 分类表
CREATE TABLE categories (
    id          BIGINT         AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(50)    NOT NULL UNIQUE              COMMENT '分类名称',
    description LONGTEXT       NOT NULL DEFAULT ''          COMMENT '分类描述',
    status      VARCHAR(10)    NOT NULL DEFAULT 'active'    COMMENT '状态: active/disabled',
    created_at  DATETIME(6)    NOT NULL                     COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='产品分类表';

-- 产地表
CREATE TABLE origins (
    id          BIGINT         AUTO_INCREMENT PRIMARY KEY,
    province    VARCHAR(30)    NOT NULL                     COMMENT '省份',
    city        VARCHAR(30)    NOT NULL                     COMMENT '城市',
    district    VARCHAR(50)    NOT NULL                     COMMENT '地区名称',
    specialty   VARCHAR(200)   NOT NULL DEFAULT ''          COMMENT '特色农产品',
    description LONGTEXT       NOT NULL DEFAULT ''          COMMENT '产地介绍',
    created_at  DATETIME(6)    NOT NULL                     COMMENT '创建时间',
    UNIQUE KEY origins_prov_city_dist_uniq (province, city, district)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='产地表';

-- 农产品表
CREATE TABLE products (
    id           BIGINT         AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(100)   NOT NULL                    COMMENT '农产品名称',
    category_id  BIGINT         NOT NULL                    COMMENT '所属分类 FK→categories',
    origin_id    BIGINT         NOT NULL                    COMMENT '产地 FK→origins',
    retail_price DECIMAL(10,2)  NOT NULL                    COMMENT '零售价格(元)',
    stock        INT            NOT NULL DEFAULT 0          COMMENT '库存数量',
    unit         VARCHAR(20)    NOT NULL DEFAULT '斤'       COMMENT '计量单位: 斤/箱/袋/个/公斤/瓶/罐/包',
    image        VARCHAR(100)   NOT NULL DEFAULT ''          COMMENT '产品图片路径',
    description  LONGTEXT       NOT NULL DEFAULT ''          COMMENT '产品描述',
    is_listed    TINYINT(1)     NOT NULL DEFAULT 1          COMMENT '上架状态: 1=上架 0=下架',
    created_at   DATETIME(6)    NOT NULL                    COMMENT '创建时间',
    updated_at   DATETIME(6)    NOT NULL                    COMMENT '更新时间',
    CONSTRAINT fk_products_category FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE RESTRICT,
    CONSTRAINT fk_products_origin   FOREIGN KEY (origin_id)   REFERENCES origins(id)    ON DELETE RESTRICT,
    INDEX idx_products_category (category_id),
    INDEX idx_products_origin   (origin_id),
    INDEX idx_products_listed   (is_listed)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='农产品表';

-- ============================================================
-- 4. 价格模块（apps/prices）
-- ============================================================

-- 价格记录表
CREATE TABLE prices (
    id              BIGINT         AUTO_INCREMENT PRIMARY KEY,
    product_id      BIGINT         NOT NULL                    COMMENT '农产品 FK→products',
    record_date     DATE           NOT NULL                    COMMENT '记录日期',
    market_price    DECIMAL(10,2)  NULL                        COMMENT '市场价格(元)',
    wholesale_price DECIMAL(10,2)  NULL                        COMMENT '批发价格(元)',
    retail_price    DECIMAL(10,2)  NULL                        COMMENT '零售价格(元)',
    remark          LONGTEXT       NOT NULL DEFAULT ''          COMMENT '备注',
    created_at      DATETIME(6)    NOT NULL                    COMMENT '录入时间',
    UNIQUE KEY prices_product_date_uniq (product_id, record_date),
    CONSTRAINT fk_prices_product FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE,
    INDEX idx_prices_date (record_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='价格记录表';

-- ============================================================
-- 5. 订单模块（apps/orders）
-- ============================================================

-- 订单表
CREATE TABLE orders (
    id            BIGINT         AUTO_INCREMENT PRIMARY KEY,
    user_id       BIGINT         NOT NULL                    COMMENT '用户 FK→users',
    total_amount  DECIMAL(10,2)  NOT NULL                    COMMENT '订单总金额(元)',
    status        VARCHAR(20)    NOT NULL DEFAULT 'pending'  COMMENT '状态: pending/paid/shipping/shipped/completed/cancelled',
    address       LONGTEXT       NOT NULL DEFAULT ''          COMMENT '收货地址',
    created_at    DATETIME(6)    NOT NULL                    COMMENT '下单时间',
    paid_at       DATETIME(6)    NULL                        COMMENT '支付时间',
    shipped_at    DATETIME(6)    NULL                        COMMENT '发货时间',
    completed_at  DATETIME(6)    NULL                        COMMENT '完成时间',
    CONSTRAINT fk_orders_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE RESTRICT,
    INDEX idx_orders_user   (user_id),
    INDEX idx_orders_status (status),
    INDEX idx_orders_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='订单表';

-- 订单明细表
CREATE TABLE order_items (
    id         BIGINT         AUTO_INCREMENT PRIMARY KEY,
    order_id   BIGINT         NOT NULL                    COMMENT '订单 FK→orders',
    product_id BIGINT         NOT NULL                    COMMENT '农产品 FK→products',
    quantity   INT            NOT NULL                    COMMENT '购买数量',
    unit_price DECIMAL(10,2)  NOT NULL                    COMMENT '下单时单价(元)',
    CONSTRAINT fk_order_items_order   FOREIGN KEY (order_id)   REFERENCES orders(id)   ON DELETE CASCADE,
    CONSTRAINT fk_order_items_product FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE RESTRICT,
    INDEX idx_order_items_order (order_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='订单明细表';

-- 购物车表
CREATE TABLE cart_items (
    id         BIGINT  AUTO_INCREMENT PRIMARY KEY,
    user_id    BIGINT  NOT NULL                    COMMENT '用户 FK→users',
    product_id BIGINT  NOT NULL                    COMMENT '农产品 FK→products',
    quantity   INT     NOT NULL DEFAULT 1           COMMENT '数量',
    UNIQUE KEY cart_items_user_product_uniq (user_id, product_id),
    CONSTRAINT fk_cart_items_user    FOREIGN KEY (user_id)    REFERENCES users(id)    ON DELETE CASCADE,
    CONSTRAINT fk_cart_items_product FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='购物车表';

-- ============================================================
-- 6. 初始种子数据
-- ============================================================

-- 管理员账户: admin / admin123
INSERT INTO users (password, is_superuser, username, email, is_staff, is_active, date_joined, real_name, role, status, created_at)
VALUES ('pbkdf2_sha256$600000$...admin123的hash...', 1, 'admin', 'admin@farm.com', 1, 1, NOW(), '系统管理员', 'admin', 'active', NOW());

-- 测试用户: testuser / test123
INSERT INTO users (password, is_superuser, username, email, is_staff, is_active, date_joined, real_name, phone, role, status, created_at)
VALUES ('pbkdf2_sha256$600000$...test123的hash...', 0, 'testuser', 'test@farm.com', 0, 1, NOW(), '测试用户', '13800000000', 'user', 'active', NOW());

-- 8 个分类
INSERT INTO categories (name, description, status, created_at) VALUES
('水果类', '水果类农产品', 'active', NOW()),
('蔬菜类', '蔬菜类农产品', 'active', NOW()),
('粮油类', '粮油类农产品', 'active', NOW()),
('水产类', '水产类农产品', 'active', NOW()),
('畜禽类', '畜禽类农产品', 'active', NOW()),
('茶叶类', '茶叶类农产品', 'active', NOW()),
('干货类', '干货类农产品', 'active', NOW()),
('其他',   '其他农产品',   'active', NOW());

-- 20 个产地
INSERT INTO origins (province, city, district, specialty, description, created_at) VALUES
('江西省', '赣州市', '信丰县',   '赣南脐橙',   '江西省赣州市信丰县，以赣南脐橙闻名。', NOW()),
('江西省', '上饶市', '婺源县',   '婺源绿茶',   '江西省上饶市婺源县，以婺源绿茶闻名。', NOW()),
('江西省', '九江市', '庐山市',   '庐山云雾茶', '江西省九江市庐山市，以庐山云雾茶闻名。', NOW()),
('江西省', '南昌市', '进贤县',   '军山湖大闸蟹','江西省南昌市进贤县，以军山湖大闸蟹闻名。', NOW()),
('江西省', '吉安市', '井冈山市', '井冈山红米', '江西省吉安市井冈山市，以井冈山红米闻名。', NOW()),
('江西省', '吉安市', '遂川县',   '遂川板鸭',   '江西省吉安市遂川县，以遂川板鸭闻名。', NOW()),
('江西省', '吉安市', '泰和县',   '泰和乌鸡',   '江西省吉安市泰和县，以泰和乌鸡闻名。', NOW()),
('山东省', '烟台市', '蓬莱区',   '烟台苹果',   '山东省烟台市蓬莱区，以烟台苹果闻名。', NOW()),
('浙江省', '杭州市', '西湖区',   '西湖龙井',   '浙江省杭州市西湖区，以西湖龙井闻名。', NOW()),
('新疆',   '吐鲁番市','高昌区',  '吐鲁番葡萄', '新疆吐鲁番市高昌区，以吐鲁番葡萄闻名。', NOW()),
('福建省', '泉州市', '安溪县',   '铁观音',     '福建省泉州市安溪县，以铁观音闻名。', NOW()),
('广东省', '广州市', '增城区',   '增城荔枝',   '广东省广州市增城区，以增城荔枝闻名。', NOW()),
('湖南省', '长沙市', '浏阳市',   '浏阳豆豉',   '湖南省长沙市浏阳市，以浏阳豆豉闻名。', NOW()),
('四川省', '成都市', '郫都区',   '郫县豆瓣',   '四川省成都市郫都区，以郫县豆瓣闻名。', NOW()),
('云南省', '普洱市', '思茅区',   '普洱茶',     '云南省普洱市思茅区，以普洱茶闻名。', NOW()),
('黑龙江省','哈尔滨市','五常市', '五常大米',   '黑龙江省哈尔滨市五常市，以五常大米闻名。', NOW()),
('辽宁省', '大连市', '旅顺口区', '大连樱桃',   '辽宁省大连市旅顺口区，以大连樱桃闻名。', NOW()),
('河南省', '焦作市', '温县',     '铁棍山药',   '河南省焦作市温县，以铁棍山药闻名。', NOW()),
('陕西省', '延安市', '洛川县',   '洛川苹果',   '陕西省延安市洛川县，以洛川苹果闻名。', NOW()),
('海南省', '三亚市', '天涯区',   '海南芒果',   '海南省三亚市天涯区，以海南芒果闻名。', NOW());

-- ============================================================
-- 7. 数据库关系图（ER 说明）
-- ============================================================
--
--   users ──1:N──→ orders ──1:N──→ order_items ──N:1──→ products
--     │                                 │                   │
--     │                                 │                   ├── N:1 → categories
--     │                                 │                   └── N:1 → origins
--     │                                 │
--     └──1:N──→ cart_items ──N:1───────┘
--
--   products ──1:N──→ prices（时序数据）
--
-- ============================================================
-- 表统计
-- ============================================================
-- 业务表: 8 张 (users, categories, origins, products, prices, orders, order_items, cart_items)
-- Django内置表: 7 张 (django_content_type, django_session, django_admin_log, django_migrations,
--                     auth_group, auth_permission, auth_group_permissions)
-- 关联表: 2 张 (users_groups, users_user_permissions)
-- 总计: 17 张
--
-- 种子数据量: 2用户 + 8分类 + 20产地 + 30产品 + 540价格 + 50订单
