# 项目结构说明

## 完整目录树

```
api_test_framework/
│
├── api/                                    # API 对象层
│   ├── __init__.py                         # 模块初始化
│   ├── base_api.py                         # API 基类
│   ├── user_api.py                         # 用户 API
│   └── product_api.py                      # 产品 API
│
├── config/                                 # 配置层
│   ├── __init__.py                         # 配置管理器
│   └── settings.yaml                       # 环境配置文件
│
├── core/                                   # 核心层
│   ├── __init__.py                         # 模块初始化
│   └── http_client.py                      # HTTP 客户端封装
│
├── data/                                   # 数据层
│   └── test_data.yaml                      # 测试数据文件
│
├── testcases/                              # 测试用例层
│   ├── __init__.py                         # 模块初始化
│   ├── conftest.py                         # pytest 配置和 fixture
│   ├── test_user_api.py                    # 用户 API 测试
│   ├── test_product_api.py                 # 产品 API 测试
│   └── test_data_driven.py                 # 数据驱动测试
│
├── utils/                                  # 工具层
│   ├── __init__.py                         # 模块初始化
│   ├── data_loader.py                      # 数据加载工具
│   ├── validator.py                        # 响应验证工具
│   ├── logger.py                           # 日志管理工具
│   └── faker_utils.py                      # 测试数据生成工具
│
├── reports/                                # 测试报告目录（自动生成）
│   ├── html/                               # HTML 报告
│   └── allure/                             # Allure 报告数据
│
├── logs/                                   # 日志目录（自动生成）
│   └── test.log                            # 测试日志
│
├── .env.example                            # 环境变量示例
├── .gitignore                              # Git 忽略文件
├── .gitlab-ci.yml                          # GitLab CI 配置
├── .github/                                # GitHub Actions 配置
│   └── workflows/
│       └── ci.yml                          # CI/CD 工作流
├── Jenkinsfile                             # Jenkins Pipeline 配置
├── pytest.ini                              # pytest 配置文件
├── requirements.txt                        # Python 依赖列表
├── run_tests.py                            # 测试运行脚本
├── __init__.py                             # 包初始化
├── README.md                               # 项目文档
├── QUICK_START.md                          # 快速开始指南
└── FRAMEWORK_DESIGN.md                     # 框架设计文档
```

## 文件说明

### 核心文件

| 文件 | 说明 | 优先级 |
|------|------|--------|
| `requirements.txt` | Python 依赖列表 | ⭐⭐⭐ |
| `pytest.ini` | pytest 配置文件 | ⭐⭐⭐ |
| `config/settings.yaml` | 环境配置文件 | ⭐⭐⭐ |
| `.env.example` | 环境变量示例 | ⭐⭐ |
| `run_tests.py` | 测试运行脚本 | ⭐⭐ |

### API 层文件

| 文件 | 说明 | 功能 |
|------|------|------|
| `api/base_api.py` | API 基类 | 提供统一的 API 调用接口 |
| `api/user_api.py` | 用户 API | 封装用户相关接口 |
| `api/product_api.py` | 产品 API | 封装产品相关接口 |

### 核心层文件

| 文件 | 说明 | 功能 |
|------|------|------|
| `core/http_client.py` | HTTP 客户端 | 封装 requests 库，提供统一的 HTTP 请求接口 |

### 工具层文件

| 文件 | 说明 | 功能 |
|------|------|------|
| `utils/data_loader.py` | 数据加载器 | 从 YAML/JSON 文件加载测试数据 |
| `utils/validator.py` | 响应验证器 | 提供各种响应验证方法 |
| `utils/logger.py` | 日志管理器 | 配置和管理日志系统 |
| `utils/faker_utils.py` | 数据生成器 | 生成各种测试数据 |

### 测试用例文件

| 文件 | 说明 | 测试内容 |
|------|------|----------|
| `testcases/conftest.py` | pytest 配置 | 定义 fixture 和钩子函数 |
| `testcases/test_user_api.py` | 用户测试 | 用户登录、注册、信息查询等 |
| `testcases/test_product_api.py` | 产品测试 | 产品创建、查询、更新、删除等 |
| `testcases/test_data_driven.py` | 数据驱动测试 | 使用 YAML 数据进行参数化测试 |

### CI/CD 文件

| 文件 | 说明 | 适用平台 |
|------|------|----------|
| `.gitlab-ci.yml` | GitLab CI 配置 | GitLab |
| `Jenkinsfile` | Jenkins Pipeline 配置 | Jenkins |
| `.github/workflows/ci.yml` | GitHub Actions 配置 | GitHub |

### 文档文件

| 文件 | 说明 | 内容 |
|------|------|------|
| `README.md` | 项目文档 | 完整的项目说明和使用指南 |
| `QUICK_START.md` | 快速开始指南 | 5 分钟上手指南 |
| `FRAMEWORK_DESIGN.md` | 框架设计文档 | 详细的设计说明和架构文档 |

## 模块依赖关系

```
testcases/
    ├── api/
    │   ├── core/
    │   └── config/
    ├── utils/
    │   ├── config/
    │   └── data/
    └── conftest.py
        ├── api/
        ├── utils/
        └── config/
```

## 数据流向

```
测试用例 (testcases/)
    ↓
API 对象层 (api/)
    ↓
HTTP 客户端 (core/)
    ↓
目标 API 服务
    ↓
响应数据
    ↓
响应验证器 (utils/validator.py)
    ↓
测试结果
    ↓
测试报告 (reports/)
```

## 配置文件加载顺序

1. `config/settings.yaml` - 基础配置
2. `.env` - 环境变量覆盖
3. 命令行参数 - 最高优先级

## 测试执行流程

```
1. pytest 启动
   ↓
2. 加载 pytest.ini 配置
   ↓
3. 加载 conftest.py 中的 fixture
   ↓
4. 收集测试用例
   ↓
5. 执行测试用例
   ↓
6. 生成测试报告
   ↓
7. 清理测试数据
```

## 扩展指南

### 添加新的 API

1. 在 `api/` 目录创建新的 API 类
2. 继承 `BaseAPI` 基类
3. 实现具体的接口方法
4. 在 `api/__init__.py` 中导出

### 添加新的测试用例

1. 在 `testcases/` 目录创建新的测试文件
2. 使用 `@allure.feature` 和 `@allure.story` 标注
3. 使用 fixture 管理测试数据
4. 使用 `ResponseValidator` 验证响应

### 添加新的测试数据

1. 在 `data/test_data.yaml` 中添加数据
2. 遵循现有数据格式
3. 使用 `DataLoader` 加载数据

### 添加新的验证方法

1. 在 `utils/validator.py` 中添加方法
2. 遵循现有命名规范
3. 添加详细的文档字符串

## 注意事项

1. **不要修改** `pytest.ini` 中的核心配置
2. **敏感信息** 不要提交到版本控制
3. **测试数据** 应该与生产数据隔离
4. **日志文件** 会自动轮转和清理
5. **报告目录** 会在每次运行时更新

## 常见路径

| 用途 | 路径 |
|------|------|
| 测试报告 | `reports/html/report.html` |
| Allure 报告 | `reports/allure-report/index.html` |
| 测试日志 | `logs/test.log` |
| 测试数据 | `data/test_data.yaml` |
| 环境配置 | `config/settings.yaml` |

---

**最后更新**：2024-02-28  
**版本**：v1.0.0
