# 快速开始指南

本指南将帮助你在 5 分钟内快速上手 API 测试框架。

## 前置要求

- Python 3.11 或更高版本
- pip 包管理器

## 安装步骤

### 1. 安装依赖

```bash
# 进入项目目录
cd api_test_framework

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境

```bash
# 复制环境变量示例文件
copy .env.example .env

# 编辑 .env 文件，设置测试环境
# TEST_ENV=dev
```

### 3. 运行第一个测试

```bash
# 运行所有测试
pytest

# 或使用运行脚本
python run_tests.py --smoke
```

### 4. 查看测试报告

```bash
# 生成 Allure 报告
allure generate reports/allure -o reports/allure-report --clean

# 打开报告（浏览器）
allure open reports/allure-report
```

## 编写你的第一个测试用例

### 步骤 1: 创建 API 类

在 `api/` 目录下创建 `my_api.py`：

```python
from api.base_api import BaseAPI

class MyAPI(BaseAPI):
    def __init__(self, client=None):
        super().__init__(client)
        self.base_endpoint = "api/v1/myresource"
    
    def get_items(self):
        response = self.client.get(self.base_endpoint)
        return self._handle_response(response, 200)
```

### 步骤 2: 编写测试用例

在 `testcases/` 目录下创建 `test_my_api.py`：

```python
import pytest
import allure
from api import MyAPI

@allure.feature("我的资源")
class TestMyAPI:
    
    @pytest.mark.smoke
    @allure.title("获取资源列表")
    def test_get_items(self, http_client):
        """测试获取资源列表"""
        # 创建 API 对象
        api = MyAPI(http_client)
        
        # 调用接口
        result = api.get_items()
        
        # 验证结果
        assert result['code'] == 0
        assert 'data' in result
```

### 步骤 3: 运行测试

```bash
# 运行新测试
pytest testcases/test_my_api.py -v
```

## 常用命令

```bash
# 运行所有测试
pytest

# 运行冒烟测试
pytest -m smoke

# 运行回归测试
pytest -m regression

# 并发运行（4个进程）
pytest -n 4

# 显示详细输出
pytest -v

# 生成 HTML 报告
pytest --html=reports/report.html --self-contained-html

# 生成 Allure 报告
pytest --alluredir=reports/allure

# 失败重试
pytest --reruns 2

# 运行指定测试文件
pytest testcases/test_user_api.py

# 运行指定测试类
pytest testcases/test_user_api.py::TestUserLogin

# 运行指定测试方法
pytest testcases/test_user_api.py::TestUserLogin::test_login_success
```

## 下一步

- 阅读 [README.md](README.md) 了解完整功能
- 查看 `testcases/` 目录下的示例测试用例
- 学习如何使用数据驱动测试
- 配置 CI/CD 集成

## 获取帮助

如有问题，请查看：
- [常见问题](README.md#常见问题)
- [最佳实践](README.md#最佳实践)
- 提交 Issue
