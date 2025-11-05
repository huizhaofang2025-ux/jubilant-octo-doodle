# 房屋管理系统

本项目为一个基于 Flask 的简易房屋管理系统，提供房屋管理、租客管理以及合同管理的核心功能，界面与提示均为中文，适合用作入门级的房屋租赁业务后台演示。

## 功能简介

- 房屋管理：录入房屋基础信息，维护状态，并支持删除空置房屋。
- 租客管理：登记租客信息，校验身份证号唯一性，并支持删除无合同绑定的租客。
- 合同管理：基于已录入的房屋和租客创建租赁合同，自动更新房屋状态，支持删除合同。
- 仪表盘：展示系统当前房屋、租客、合同的数量统计。

## 快速开始

1. 创建并激活虚拟环境（可选）：

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. 安装依赖：

   ```bash
   pip install -r requirements.txt
   ```

3. 启动开发服务器：

   ```bash
   python run.py
   ```

4. 打开浏览器访问 `http://127.0.0.1:5000`，即可使用系统。

## 目录结构

```
├── app
│   ├── __init__.py          # Flask 应用工厂与全局设置
│   ├── config.py            # 配置文件（数据库、密钥等）
│   ├── models.py            # 数据模型定义
│   ├── routes.py            # 业务路由与逻辑
│   ├── static
│   │   └── style.css        # 简易样式文件
│   └── templates
│       ├── base.html
│       ├── index.html
│       ├── houses.html
│       ├── tenants.html
│       └── contracts.html
├── requirements.txt         # Python 依赖
└── run.py                   # 程序入口
```

## 数据说明

- 默认使用 SQLite 数据库，数据库文件 `house_manager.db` 将在首次运行时自动生成于项目根目录。
- 可通过设置环境变量 `DATABASE_URL` 和 `SECRET_KEY` 覆盖默认配置。

## 下一步建议

- 增加用户认证与权限控制，保障数据安全。
- 提供合同导出、报表统计等高级功能。
- 接入更多字段（如房屋图片、押金、缴费记录等）以满足复杂场景。