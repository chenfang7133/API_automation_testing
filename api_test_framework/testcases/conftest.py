"""
Pytest配置文件
包含fixture和钩子函数
"""
import pytest
import allure
from pathlib import Path

from ..api import UserAPI, ProductAPI
from ..core import HttpClient
from ..utils import DataLoader, faker
from ..config import config


# ==================== Fixtures ====================

@pytest.fixture(scope="session")
def base_url():
    """获取基础URL"""
    return config.base_url


@pytest.fixture(scope="function")
def http_client():
    """HTTP客户端fixture"""
    client = HttpClient()
    yield client
    client.close()


@pytest.fixture(scope="function")
def user_api(http_client):
    """用户API fixture"""
    return UserAPI(http_client)


@pytest.fixture(scope="function")
def product_api(http_client):
    """产品API fixture"""
    return ProductAPI(http_client)


@pytest.fixture(scope="function")
def auth_token(user_api):
    """
    获取认证Token
    自动登录并返回Token
    """
    # 使用测试账号登录
    token = user_api.login("testuser", "password123")
    return token


@pytest.fixture(scope="function")
def authenticated_user_api(user_api, auth_token):
    """
    已认证的用户API
    自动设置Token
    """
    user_api.set_token(auth_token)
    return user_api


@pytest.fixture(scope="function")
def test_user_data():
    """生成测试用户数据"""
    return faker.generate_user_data()


@pytest.fixture(scope="function")
def test_product_data():
    """生成测试产品数据"""
    return faker.generate_product_data()


@pytest.fixture(scope="function")
def created_product(authenticated_user_api, test_product_data):
    """
    创建测试产品
    测试结束后自动删除
    """
    # 创建产品
    response = authenticated_user_api.create_product(test_product_data)
    product_id = response['data']['id']
    
    yield product_id
    
    # 清理：删除产品
    try:
        authenticated_user_api.delete_product(product_id)
    except:
        pass


@pytest.fixture(scope="function")
def load_test_data():
    """加载测试数据的fixture"""
    def _load_data(data_key: str):
        data_file = Path(__file__).parent.parent / "data" / "test_data.yaml"
        return DataLoader.get_test_data(data_file, data_key)
    
    return _load_data


# ==================== Hooks ====================

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    钩子函数：在测试报告中添加截图和日志
    """
    outcome = yield
    report = outcome.get_result()
    
    # 只在测试结束时处理
    if report.when == "call":
        # 如果测试失败，添加Allure附件
        if report.failed:
            # 添加测试名称
            allure.attach(
                f"测试用例: {item.nodeid}",
                name="测试用例名称",
                attachment_type=allure.attachment_type.TEXT
            )
            
            # 添加失败信息
            if call.excinfo:
                allure.attach(
                    str(call.excinfo.value),
                    name="失败原因",
                    attachment_type=allure.attachment_type.TEXT
                )


def pytest_configure(config):
    """
    Pytest配置钩子
    注册自定义标记
    """
    config.addinivalue_line("markers", "smoke: 冒烟测试")
    config.addinivalue_line("markers", "regression: 回归测试")
    config.addinivalue_line("markers", "api: API测试")
    config.addinivalue_line("markers", "slow: 慢速测试")
    config.addinivalue_line("markers", "critical: 关键路径测试")


def pytest_collection_modifyitems(items):
    """
    修改测试项
    自动添加标记
    """
    for item in items:
        # 根据文件路径自动添加标记
        if "test_user" in str(item.fspath):
            item.add_marker(pytest.mark.api)
        elif "test_product" in str(item.fspath):
            item.add_marker(pytest.mark.api)
