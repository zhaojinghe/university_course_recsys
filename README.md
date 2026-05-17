# 高校课程推荐系统（Django + Vue3）

基于协同过滤算法的高校课程推荐系统。用户端为 Django 模板 + Bootstrap 5，管理端为 Vue3 SPA。

## 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 8
- 数据库密码：123456（见下方配置）

## 数据库初始化

1. 创建数据库并导入表结构与测试数据：

```bash
mysql -u root -p123456 < server/sql/db_university_recsys.sql
```

或使用 MySQL 客户端执行 `server/sql/db_university_recsys.sql`。数据库名为 `db_university_recsys`，表以 `db_` 开头，每张表含 10 条测试数据。测试用户密码为 **123456**（MD5 存储）。

## 后端（Django）

```bash
cd server
pip install -r requirements.txt
```

在 `server/server/settings.py` 中数据库已配置为 MySQL（库名 `db_university_recsys`，用户 root，密码 123456）。若需修改，请编辑 `DATABASES`。

创建管理员账号（用于管理端 Vue 登录与 Django 自带 /admin/）：

**方式一（推荐）**：一键创建默认管理员（用户名 `admin`，密码 `123456`）：

```bash
python manage.py create_admin
```

**方式二**：自定义用户名与密码：

```bash
python manage.py createsuperuser
```

按提示设置用户名、邮箱、密码。该用户需为**管理员**（is_staff=True），createsuperuser 默认会勾选。

启动服务：

```bash
python manage.py runserver
```

用户端页面：<http://127.0.0.1:8000/>  
Django 自带后台：<http://127.0.0.1:8000/admin/>

## 前端管理端（Vue3）

```bash
cd client
npm install
npm run dev
```

管理端地址：<http://localhost:5173/>（开发时通过 Vite 代理请求后端 `/api/admin/`）。

**登录**：使用 Django 管理员账号登录。若已执行 `python manage.py create_admin`，则使用 **用户名 `admin`，密码 `123456`**。

## 功能概览

### 用户端（Django 模板 + Bootstrap 5）

- 首页、用户登录/注册、个人中心
- 课程推荐（基于物品协同过滤 + 余弦相似度）
- 全部课程、智能搜索、课程详情
- 学习进度、学习资料、交流社区、在线考试

### 管理端（Vue3 + Element Plus）

- 仪表盘（参与人数、学习时长、课程数据等统计与图表）
- 用户管理、课程类型、课程管理（含封面上传与预览）
- 学习进度、课程评价、互动交流、考试与题目、系统配置

### 协同过滤

- 物品协同：课程类型匹配度 + 课程共选频次相似度（余弦相似度），见 `server/recommendation/item_cf.py`。

## 项目结构

- `server/`：Django 项目（接口 + 用户端模板）
- `server/sql/`：MySQL 建表及测试数据
- `server/templates/`：用户端 HTML 模板
- `client/`：Vue3 管理端 SPA

## 注意事项

- 测试用户（db_user 表）密码为 123456，对应 MD5：`e10adc3949ba59abbe56e057f20f883e`。
- 管理端与后端跨域已通过 django-cors-headers 与 Vite 代理处理；管理端请求需带 Cookie（withCredentials）以使用 Session 鉴权。
