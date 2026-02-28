# 企业级 JSON API 自动化测试框架

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![Pytest](https://img.shields.io/badge/Pytest-7.4+-green.svg)](https://docs.pytest.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一套基于 Python 生态的企业级 JSON API (RESTful) 自动化测试框架，采用数据驱动、分层架构设计，支持多环境切换、CI/CD 集成，可快速融入企业 DevOps 流程。

## 📋 目录

- [特性](#特性)
- [技术栈](#技术栈)
- [设计原则](#设计原则)
- [目录结构](#目录结构)
- [快速开始](#快速开始)
- [核心功能](#核心功能)
- [使用指南](#使用指南)
- [CI/CD 集成](#cicd-集成)
- [最佳实践](#最佳实践)
- [常见问题](#常见问题)

## ✨ 特性

- 🎯 **数据驱动测试**：支持 YAML/JSON 格式的测试数据，实现测试与数据分离
- 🏗️ **分层架构**：清晰的代码分层，易于维护和扩展
- 🌍 **多环境支持**：一键切换 dev/test/staging/prod 环境
- 🔐 **统一鉴权管理**：自动处理 Token 认证和会话管理
- 📊 **丰富的报告**：支持 HTML、Allure 等多种测试报告
- 🚀 **并发执行**：支持 pytest-xdist 并发测试，提升执行效率
- 🔄 **自动重试**：失败用例自动重试，提高测试稳定性
- 🎨 **Allure 集成**：美观的测试报告，支持历史趋势分析
- 🤖 **CI/CD 友好**：提供 GitLab CI、Jenkins、GitHub Actions 配置
- 🛠️ **工具齐全**：内置数据生成、响应验证、日志管理等工具

## 🛠️ 技术栈

| 组件 | 版本 | 说明 |
|------|------|------|
| Python | 3.11+ | 编程语言 |
| Pytest | 7.4+ | 测试框架 |
| Requests | 2.31+ | HTTP 客户端 |
| Allure | 2.13+ | 测试报告 |
| PyYAML | 6.0+ | YAML 解析 |
| Faker | 20.1+ | 测试数据生成 |
| Loguru | 0.7+ | 日志管理 |

### 选型理由

1. **Pytest**：功能强大、插件丰富、社区活跃，支持参数化、fixture、并发等高级特性
2. **Requests**：简洁易用的 HTTP 库，支持会话管理、重试机制、自动编码
3. **Allure**：美观的测试报告，支持历史趋势、失败截图、环境信息等
4. **PyYAML**：人类可读的数据格式，便于维护测试数据
5. **Faker**：生成各种类型的测试数据，避免硬编码

## 🎨 设计原则

### 1. 数据驱动
测试数据与测试代码分离，通过 YAML/JSON 文件管理测试数据，实现：
- 测试用例参数化
- 测试数据集中管理
- 便于维护和扩展

### 2. 分层架构
采用清晰的分层设计：
- **API 层**：封装业务接口，提供统一的调用接口
- **测试层**：编写测试用例，调用 API 层
- **数据层**：管理测试数据和配置
- **工具层**：提供通用工具类

### 3. 环境无关性
通过配置文件管理多环境配置，支持：
- 一键切换测试环境
- 环境变量覆盖
- 配置集中管理

### 4. 高内聚低耦合
- 每个模块职责单一
- 模块间依赖最小化
- 便于单元测试和重构

## 📁 目录结构

```
api_test_framework/
├── api/                    # API 层
│   ├── __init__.py
│   ├── base_api.py        # API 基类
│   ├── user_api.py        # 用户 API
│   └── product_api.py     # 产品 API
├── config/                 # 配置层
│   ├── __init__.py
│   └── settings.yaml      # 配置文件
├── core/                   # 核心层
│   ├── __init__.py
│   └── http_client.py     # HTTP 客户端
├── data/                   # 数据层
│   └── test_data.yaml     # 测试数据
├── testcases/              # 测试层
│   ├── __init__.py
│   ├── conftest.py        # pytest 配置
│   ├── test_user_api.py   # 用户测试
│   ├── test_product_api.py# 产品测试
│   └── test_data_driven.py# 数据驱动测试
├── utils/                  # 工具层
│   ├── __init__.py
│   ├── data_loader.py     # 数据加载
│   ├── validator.py       # 响应验证
│   ├── logger.py          # 日志管理
│   └── faker_utils.py     # 数据生成
├── reports/                # 报告目录
├── logs/                   # 日志目录
├── .env.example           # 环境变量示例
├── .gitignore             # Git 忽略文件
├── .gitlab-ci.yml         # GitLab CI 配置
├── Jenkinsfile            # Jenkins 配置
├── pytest.ini             # pytest 配置
├── requirements.txt       # 依赖列表
├── run_tests.py           # 测试运行脚本
└── README.md              # 项目文档
```

## 🚀 快速开始

### 1. 环境准备

```bash
# 克隆项目
git clone <repository-url>
cd api_test_framework

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境

```bash
# 复制环境变量文件
cp .env.example .env

# 编辑 .env 文件，配置测试环境
TEST_ENV=dev
```

### 3. 运行测试

```bash
# 运行所有测试
pytest

# 运行冒烟测试
pytest -m smoke

# 运行回归测试
pytest -m regression

# 使用运行脚本
python run_tests.py --smoke
python run_tests.py --regression
python run_tests.py --full
```

### 4. 查看报告

```bash
# 生成 Allure 报告
allure generate reports/allure -o reports/allure-report --clean

# 打开报告
allure open reports/allure-report
```

## 💡 核心功能

### 1. HTTP 客户端封装

```python
from core import HttpClient

# 创建客户端
client = HttpClient()

# 发送请求
response = client.get('/api/v1/users')
response = client.post('/api/v1/users/login', json_data={'username': 'test', 'password': '123'})

# 设置 Token
client.set_token('your_token_here')
```

### 2. API 对象层

```python
from api import UserAPI

# 创建 API 对象
user_api = UserAPI()

# 登录
token = user_api.login('testuser', 'password123')

# 获取用户信息
user_info = user_api.get_user_info()
```

### 3. 数据驱动测试

```python
import pytest
from utils import DataLoader

# 加载测试数据
test_data = DataLoader.get_test_data('data/test_data.yaml', 'user_login')

# 参数化测试
@pytest.mark.parametrize('case_data', test_data)
def test_login(user_api, case_data):
    # 执行测试
    result = user_api.login(case_data['username'], case_data['password'])
    # 验证结果
    assert result['code'] == case_data['expected_code']
```

### 4. 响应验证

```python
from utils import ResponseValidator

# 验证状态码
ResponseValidator.validate_status_code(response, 200)

# 验证业务码
ResponseValidator.validate_response_code(data, 0)

# 验证字段值
ResponseValidator.validate_field_value(data, 'data.user.id', 123)
```

### 5. 测试数据生成

```python
from utils import faker

# 生成用户数据
user_data = faker.generate_user_data()

# 生成产品数据
product_data = faker.generate_product_data()
```

## 📖 使用指南

### 编写测试用例

```python
import pytest
import allure
from api import UserAPI
from utils import ResponseValidator

@allure.feature("用户管理")
@allure.story("用户登录")
class TestUserLogin:
    
    @pytest.mark.smoke
    @allure.title("正常登录")
    def test_login_success(self, user_api):
        """测试正常登录"""
        # 执行登录
        token = user_api.login("testuser", "password123")
        
        # 验证结果
        assert token is not None
        assert len(token) > 0
```

### 添加新的 API

1. 在 `api/` 目录下创建新的 API 类
2. 继承 `BaseAPI` 基类
3. 实现具体的接口方法

```python
from api.base_api import BaseAPI

class OrderAPI(BaseAPI):
    def __init__(self, client=None):
        super().__init__(client)
        self.base_endpoint = "api/v1/orders"
    
    def create_order(self, order_data):
        response = self.client.post(self.base_endpoint, json_data=order_data)
        return self._handle_response(response, 201)
```

### 添加测试数据

在 `data/test_data.yaml` 中添加测试数据：

```yaml
order_create:
  - case_id: "ORDER_001"
    case_name: "创建订单成功"
    order_data:
      product_id: 1
      quantity: 2
    expected_status: 201
    expected_result:
      code: 0
      message: "创建成功"
```

## 🔄 CI/CD 集成

### GitLab CI

框架已提供 `.gitlab-ci.yml` 配置文件，包含以下阶段：
- **install**：安装依赖
- **test**：运行测试（冒烟/回归/完整）
- **report**：生成测试报告
- **notify**