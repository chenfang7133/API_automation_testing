# 使用示例

本文档提供了框架的详细使用示例，帮助你快速上手。

## 目录

- [基础示例](#基础示例)
- [API 封装示例](#api-封装示例)
- [测试用例示例](#测试用例示例)
- [数据驱动示例](#数据驱动示例)
- [高级用法](#高级用法)

## 基础示例

### 1. 简单的 GET 请求

```python
from core import HttpClient

# 创建客户端
client = HttpClient()

# 发送 GET 请求
response = client.get('/api/v1/users')

# 获取响应数据
data = response.json()
print(data)
```

### 2. POST 请求

```python
from core import HttpClient

client = HttpClient()

# 发送 POST 请求
response = client.post(
    '/api/v1/users',
    json_data={
        'username': 'testuser',
        'password': 'password123',
        'email': 'test@example.com'
    }
)

# 检查状态码
if response.status_code == 201:
    print('创建成功')
```

### 3. 带认证的请求

```python
from core import HttpClient

client = HttpClient()

# 设置 Token
client.set_token('your_token_here')

# 发送需要认证的请求
response = client.get('/api/v1/users/me')
```

## API 封装示例

### 1. 创建新的 API 类

```python
from api.base_api import BaseAPI

class OrderAPI(BaseAPI):
    """订单 API"""
    
    def __init__(self, client=None):
        super().__init__(client)
        self.base_endpoint = "api/v1/orders"
    
    def create_order(self, order_data):
        """创建订单"""
        response = self.client.post(
            self.base_endpoint,
            json_data=order_data
        )
        return self._handle_response(response, 201)
    
    def get_order(self, order_id):
        """获取订单详情"""
        response = self.client.get(f"{self.base_endpoint}/{order_id}")
        return self._handle_response(response, 200)
    
    def get_order_list(self, page=1, page_size=20):
        """获取订单列表"""
        response = self.client.get(
            self.base_endpoint,
            params={
                'page': page,
                'page_size': page_size
            }
        )
        return self._handle_response(response, 200)
    
    def cancel_order(self, order_id):
        """取消订单"""
        response = self.client.delete(f"{self.base_endpoint}/{order_id}")
        return self._handle_response(response, 204)
```

### 2. 使用 API 类

```python
from api import OrderAPI

# 创建 API 对象
order_api = OrderAPI()

# 创建订单
order_data = {
    'product_id': 1,
    'quantity': 2,
    'address': '测试地址'
}
result = order_api.create_order(order_data)
print(f"订单创建成功，ID: {result['data']['id']}")

# 获取订单详情
order_id = result['data']['id']
order = order_api.get_order(order_id)
print(f"订单详情: {order}")
```

## 测试用例示例

### 1. 基础测试用例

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
        
        # 记录日志
        logger.info(f"登录成功，Token: {token[:20]}...")
    
    @pytest.mark.regression
    @allure.title("密码错误")
    def test_login_with_wrong_password(self, user_api):
        """测试密码错误"""
        # 使用错误的密码登录
        with pytest.raises(AssertionError):
            user_api.login("testuser", "wrong_password")
```

### 2. 使用 Fixture

```python
import pytest
from api import ProductAPI
from utils import faker

@pytest.fixture
def test_product():
    """创建测试产品"""
    product_data = faker.generate_product_data()
    return product_data

@pytest.fixture
def created_product(authenticated_api, test_product):
    """创建并返回产品，测试后自动删除"""
    # 创建产品
    result = authenticated_api.create_product(test_product)
    product_id = result['data']['id']
    
    yield product_id
    
    # 清理：删除产品
    try:
        authenticated_api.delete_product(product_id)
    except:
        pass

def test_update_product(authenticated_api, created_product):
    """测试更新产品"""
    # 更新产品
    update_data = {
        'name': '更新后的产品名称',
        'price': 199.99
    }
    result = authenticated_api.update_product(created_product, update_data)
    
    # 验证结果
    assert result['data']['name'] == update_data['name']
    assert result['data']['price'] == update_data['price']
```

### 3. 参数化测试

```python
import pytest

@pytest.mark.parametrize("username,password,expected", [
    ("testuser", "password123", True),
    ("wronguser", "password123", False),
    ("testuser", "wrongpassword", False),
])
def test_login_scenarios(user_api, username, password, expected):
    """测试多种登录场景"""
    if expected:
        token = user_api.login(username, password)
        assert token is not None
    else:
        with pytest.raises(AssertionError):
            user_api.login(username, password)
```

## 数据驱动示例

### 1. 准备测试数据

在 `data/test_data.yaml` 中添加数据：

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
    is_valid: true
    
  - case_id: "ORDER_002"
    case_name: "产品不存在"
    order_data:
      product_id: 99999
      quantity: 1
    expected_status: 404
    expected_result:
      code: 4001
      message: "产品不存在"
    is_valid: false
```

### 2. 编写数据驱动测试

```python
import pytest
import allure
from api import OrderAPI
from utils import DataLoader, ResponseValidator

@allure.feature("订单管理")
@allure.story("数据驱动-订单创建")
class TestOrderCreateDataDriven:
    
    @pytest.mark.regression
    @pytest.mark.parametrize(
        "case_data",
        DataLoader.get_test_data("data/test_data.yaml", "order_create")
    )
    @allure.title("订单创建 - {case_data[case_name]}")
    def test_create_order_data_driven(self, authenticated_api, case_data):
        """数据驱动测试订单创建"""
        
        with allure.step(f"执行测试用例: {case_data['case_id']}"):
            logger.info(f"测试数据: {case_data}")
            
            if case_data['is_valid']:
                # 有效用例
                result = authenticated_api.create_order(case_data['order_data'])
                ResponseValidator.validate_response_code(result, 0)
                
                # 清理：删除订单
                try:
                    order_id = result['data']['id']
                    authenticated_api.cancel_order(order_id)
                except:
                    pass
            else:
                # 无效用例
                with pytest.raises(AssertionError):
                    authenticated_api.create_order(case_data['order_data'])
```

## 高级用法

### 1. 响应验证

```python
from utils import ResponseValidator

# 验证状态码
ResponseValidator.validate_status_code(response, 200)

# 验证业务码
ResponseValidator.validate_response_code(data, 0)

# 验证消息
ResponseValidator.validate_response_message(data, "操作成功")

# 验证字段值
ResponseValidator.validate_field_value(data, "data.user.id", 123)

# 验证字段存在
ResponseValidator.validate_field_exists(data, "data.user.email")

# 验证字段类型
ResponseValidator.validate_field_type(data, "data.user.age", int)

# 验证响应结构
ResponseValidator.validate_response_structure(
    data['data'],
    ['id', 'name', 'price', 'stock']
)
```

### 2. JSON Schema 验证

```python
from utils import ResponseValidator

# 定义 Schema
schema = {
    "type": "object",
    "properties": {
        "code": {"type": "integer"},
        "message": {"type": "string"},
        "data": {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "price": {"type": "number"}
            },
            "required": ["id", "name", "price"]
        }
    },
    "required": ["code", "message", "data"]
}

# 验证响应
ResponseValidator.validate_json_schema(response_data, schema)
```

### 3. 测试数据生成

```python
from utils import faker

# 生成用户数据
user_data = faker.generate_user_data()
print(user_data)
# {
#     'username': 'john_doe',
#     'password': 'Abc123!@#',
#     'email': 'john.doe@example.com',
#     'phone': '13800138000',
#     'name': 'John Doe',
#     'address': '北京市朝阳区...'
# }

# 生成产品数据
product_data = faker.generate_product_data()
print(product_data)
# {
#     'name': '产品-1234',
#     'description': '这是一个测试产品...',
#     'price': 99.99,
#     'category_id': 1,
#     'stock': 100
# }

# 生成单个数据
username = faker.generate_username()
email = faker.generate_email()
phone = faker.generate_phone()
password = faker.generate_password(length=12)
```

### 4. 日志记录

```python
from loguru import logger

# 记录不同级别的日志
logger.debug("调试信息")
logger.info("普通信息")
logger.warning("警告信息")
logger.error("错误信息")
logger.critical("严重错误")

# 记录结构化数据
logger.info("用户登录", extra={
    "username": "testuser",
    "ip": "192.168.1.1",
    "timestamp": "2024-02-28 10:00:00"
})
```

### 5. 环境切换

```python
from config import config

# 获取当前环境
print(f"当前环境: {config.env}")

# 获取配置
print(f"Base URL: {config.base_url}")
print(f"超时时间: {config.timeout}")

# 获取数据库配置
db_config = config.database
print(f"数据库: {db_config['host']}:{db_config['port']}")
```

### 6. 并发测试

```bash
# 使用 4 个进程并发执行
pytest -n 4

# 使用自动检测的进程数
pytest -n auto

# 并发执行特定测试
pytest testcases/test_user_api.py -n 2
```

### 7. 失败重试

```bash
# 失败后重试 2 次
pytest --reruns 2

# 失败后延迟 5 秒重试
pytest --reruns 2 --reruns-delay 5

# 只对特定错误重试
pytest --reruns 2 --only-rerun AssertionError
```

### 8. 测试标记

```bash
# 运行冒烟测试
pytest -m smoke

# 运行回归测试
pytest -m regression

# 运行关键测试
pytest -m critical

# 运行多个标记
pytest -m "smoke or regression"

# 排除某些标记
pytest -m "not slow"
```

### 9. 生成报告

```bash
# 生成 HTML 报告
pytest --html=reports/report.html --self-contained-html

# 生成 Allure 报告
pytest --alluredir=reports/allure

# 生成并打开 Allure 报告
pytest --alluredir=reports/allure
allure generate reports/allure -o reports/allure-report --clean
allure open reports/allure-report
```

### 10. 使用运行脚本

```bash
# 运行冒烟测试
python run_tests.py --smoke

# 运行回归测试
python run_tests.py --regression

# 运行完整测试
python run_tests.py --full

# 指定环境
python run_tests.py --full --env test

# 并发执行
python run_tests.py --full --workers 4

# 生成 Allure 报告
python run_tests.py --full --allure
```

## 完整示例

### 完整的测试用例示例

```python
import pytest
import allure
from loguru import logger
from api import ProductAPI
from utils import ResponseValidator, faker

@allure.feature("产品管理")
@allure.story("产品CRUD操作")
class TestProductCRUD:
    """产品 CRUD 操作测试"""
    
    @pytest.fixture
    def product_data(self):
        """生成测试产品数据"""
        return faker.generate_product_data()
    
    @pytest.fixture
    def created_product(self, authenticated_api, product_data):
        """创建产品并返回ID，测试后自动删除"""
        with allure.step("创建测试产品"):
            result = authenticated_api.create_product(product_data)
            product_id = result['data']['id']
            logger.info(f"产品创建成功，ID: {product_id}")
        
        yield product_id
        
        with allure.step("清理测试数据"):
            try:
                authenticated_api.delete_product(product_id)
                logger.info(f"产品删除成功，ID: {product_id}")
            except Exception as e:
                logger.error(f"产品删除失败: {e}")
    
    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("创建产品")
    def test_create_product(self, authenticated_api, product_data):
        """测试创建产品"""
        with allure.step("执行创建产品操作"):
            result = authenticated_api.create_product(product_data)
        
        with allure.step("验证创建结果"):
            ResponseValidator.validate_response_code(result, 0)
            ResponseValidator.validate_response_structure(
                result['data'],
                ['id', 'name', 'price', 'stock']
            )
            assert result['data']['name'] == product_data['name']
            logger.info(f"产品创建验证通过: {result['data']}")
    
    @pytest.mark.smoke
    @allure.title("查询产品详情")
    def test_get_product(self, authenticated_api, created_product):
        """测试查询产品详情"""
        with allure.step("查询产品详情"):
            result = authenticated_api.get_product(created_product)
        
        with allure.step("验证查询结果"):
            ResponseValidator.validate_response_code(result, 0)
            assert result['data']['id'] == created_product
            logger.info(f"产品详情: {result['data']}")
    
    @pytest.mark.regression
    @allure.title("更新产品信息")
    def test_update_product(self, authenticated_api, created_product):
        """测试更新产品信息"""
        update_data = {
            'name': '更新后的产品名称',
            'price': 199.99,
            'stock': 50
        }
        
        with allure.step("更新产品信息"):
            result = authenticated_api.update_product(created_product, update_data)
        
        with allure.step("验证更新结果"):
            ResponseValidator.validate_response_code(result, 0)
            assert result['data']['name'] == update_data['name']
            assert result['data']['price'] == update_data['price']
            assert result['data']['stock'] == update_data['stock']
            logger.info(f"产品更新验证通过: {result['data']}")
    
    @pytest.mark.regression
    @allure.title("删除产品")
    def test_delete_product(self, authenticated_api, product_data):
        """测试删除产品"""
        # 创建产品
        with allure.step("创建测试产品"):
            result = authenticated_api.create_product(product_data)
            product_id = result['data']['id']
        
        # 删除产品
        with allure.step("删除产品"):
            result = authenticated_api.delete_product(product_id)
        
        # 验证删除
        with allure.step("验证删除结果"):
            # 删除成功通常返回 204 或 200
            assert result is None or result.get('code') == 0
            logger.info(f"产品删除验证通过，ID: {product_id}")
```

---

**最后更新**：2024-02-28  
**版本**：v1.0.0
