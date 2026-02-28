"""
用户API测试用例
包含登录、注册、用户信息查询等测试
"""
import pytest
import allure
from loguru import logger

from ..api import UserAPI
from ..utils import ResponseValidator, faker


@allure.feature("用户管理")
@allure.story("用户登录")
class TestUserLogin:
    """用户登录测试类"""
    
    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("正常登录")
    @allure.description("使用正确的用户名和密码登录")
    def test_login_success(self, user_api):
        """测试正常登录"""
        with allure.step("执行登录操作"):
            token = user_api.login("testuser", "password123")
        
        with allure.step("验证Token"):
            assert token is not None
            assert len(token) > 0
            logger.info(f"登录成功，Token: {token[:20]}...")
    
    @pytest.mark.regression
    @allure.title("用户名不存在")
    @allure.description("使用不存在的用户名登录")
    def test_login_with_nonexistent_user(self, user_api):
        """测试用户名不存在"""
        with allure.step("使用不存在的用户名登录"):
            with pytest.raises(AssertionError) as exc_info:
                user_api.login("nonexistent_user", "password123")
        
        with allure.step("验证错误信息"):
            assert "401" in str(exc_info.value)
    
    @pytest.mark.regression
    @allure.title("密码错误")
    @allure.description("使用错误的密码登录")
    def test_login_with_wrong_password(self, user_api):
        """测试密码错误"""
        with allure.step("使用错误的密码登录"):
            with pytest.raises(AssertionError) as exc_info:
                user_api.login("testuser", "wrong_password")
        
        with allure.step("验证错误信息"):
            assert "401" in str(exc_info.value)
    
    @pytest.mark.regression
    @allure.title("用户名为空")
    @allure.description("用户名为空时登录")
    def test_login_with_empty_username(self, user_api):
        """测试用户名为空"""
        with allure.step("用户名为空登录"):
            with pytest.raises(AssertionError) as exc_info:
                user_api.login("", "password123")
        
        with allure.step("验证错误信息"):
            assert "400" in str(exc_info.value)


@allure.feature("用户管理")
@allure.story("用户注册")
class TestUserRegister:
    """用户注册测试类"""
    
    @pytest.mark.regression
    @allure.title("正常注册")
    @allure.description("使用有效信息注册新用户")
    def test_register_success(self, user_api, test_user_data):
        """测试正常注册"""
        with allure.step("生成测试数据"):
            username = test_user_data['username']
            password = test_user_data['password']
            email = test_user_data['email']
        
        with allure.step("执行注册操作"):
            result = user_api.register(username, password, email)
        
        with allure.step("验证注册结果"):
            ResponseValidator.validate_response_code(result, 0)
            ResponseValidator.validate_response_message(result, "注册成功")
            logger.info(f"注册成功: {username}")


@allure.feature("用户管理")
@allure.story("用户信息查询")
class TestUserInfo:
    """用户信息查询测试类"""
    
    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("获取当前用户信息")
    @allure.description("获取已登录用户的个人信息")
    def test_get_current_user_info(self, authenticated_user_api):
        """测试获取当前用户信息"""
        with allure.step("获取当前用户信息"):
            result = authenticated_user_api.get_user_info()
        
        with allure.step("验证响应数据"):
            ResponseValidator.validate_response_code(result, 0)
            ResponseValidator.validate_response_structure(result['data'], ['id', 'username', 'email'])
            logger.info(f"用户信息: {result['data']}")
    
    @pytest.mark.regression
    @allure.title("获取指定用户信息")
    @allure.description("根据用户ID获取用户信息")
    def test_get_user_by_id(self, authenticated_user_api):
        """测试获取指定用户信息"""
        with allure.step("获取用户ID为1的信息"):
            result = authenticated_user_api.get_user_info(user_id=1)
        
        with allure.step("验证响应数据"):
            ResponseValidator.validate_response_code(result, 0)
            assert result['data']['id'] == 1
            logger.info(f"用户信息: {result['data']}")


@allure.feature("用户管理")
@allure.story("用户列表查询")
class TestUserList:
    """用户列表查询测试类"""
    
    @pytest.mark.smoke
    @allure.title("获取用户列表")
    @allure.description("分页获取用户列表")
    def test_get_user_list(self, authenticated_user_api):
        """测试获取用户列表"""
        with allure.step("获取第一页用户列表"):
            result = authenticated_user_api.get_user_list(page=1, page_size=20)
        
        with allure.step("验证响应数据"):
            ResponseValidator.validate_response_code(result, 0)
            ResponseValidator.validate_response_structure(result['data'], ['total', 'items'])
            assert isinstance(result['data']['items'], list)
            logger.info(f"用户总数: {result['data']['total']}")
    
    @pytest.mark.regression
    @allure.title("分页查询用户列表")
    @allure.description("测试分页功能")
    def test_get_user_list_with_pagination(self, authenticated_user_api):
        """测试分页查询"""
        with allure.step("获取第一页"):
            page1 = authenticated_user_api.get_user_list(page=1, page_size=10)
        
        with allure.step("获取第二页"):
            page2 = authenticated_user_api.get_user_list(page=2, page_size=10)
        
        with allure.step("验证分页结果"):
            assert page1['data']['items'] != page2['data']['items']
            logger.info("分页功能正常")
