"""
数据驱动测试用例
使用YAML文件中的测试数据进行参数化测试
"""
import pytest
import allure
from loguru import logger

from ..api import UserAPI, ProductAPI
from ..utils import DataLoader, ResponseValidator


@allure.feature("用户管理")
@allure.story("数据驱动-用户登录")
class TestUserLoginDataDriven:
    """用户登录数据驱动测试"""
    
    @pytest.fixture
    def login_data(self, load_test_data):
        """加载登录测试数据"""
        return load_test_data('user_login')
    
    @pytest.mark.regression
    @pytest.mark.parametrize("case_data", DataLoader.get_test_data("data/test_data.yaml", "user_login"))
    @allure.title("用户登录 - {case_data[case_name]}")
    @allure.description("使用数据驱动测试用户登录功能")
    def test_login_data_driven(self, user_api, case_data):
        """
        数据驱动测试用户登录
        
        Args:
            user_api: 用户API对象
            case_data: 测试用例数据
        """
        with allure.step(f"执行测试用例: {case_data['case_id']} - {case_data['case_name']}"):
            logger.info(f"测试数据: {case_data}")
            
            # 执行登录
            if case_data['is_valid']:
                # 有效用例
                token = user_api.login(case_data['username'], case_data['password'])
                assert token is not None
                logger.info(f"登录成功: {case_data['case_name']}")
            else:
                # 无效用例
                with pytest.raises(AssertionError):
                    user_api.login(case_data['username'], case_data['password'])
                logger.info(f"登录失败符合预期: {case_data['case_name']}")


@allure.feature("产品管理")
@allure.story("数据驱动-产品创建")
class TestProductCreateDataDriven:
    """产品创建数据驱动测试"""
    
    @pytest.mark.regression
    @pytest.mark.parametrize("case_data", DataLoader.get_test_data("data/test_data.yaml", "product_create"))
    @allure.title("产品创建 - {case_data[case_name]}")
    @allure.description("使用数据驱动测试产品创建功能")
    def test_create_product_data_driven(self, authenticated_user_api, case_data):
        """
        数据驱动测试产品创建
        
        Args:
            authenticated_user_api: 已认证的产品API对象
            case_data: 测试用例数据
        """
        with allure.step(f"执行测试用例: {case_data['case_id']} - {case_data['case_name']}"):
            logger.info(f"测试数据: {case_data}")
            
            # 执行创建产品
            if case_data['is_valid']:
                # 有效用例
                result = authenticated_user_api.create_product(case_data['product_data'])
                ResponseValidator.validate_response_code(result, 0)
                logger.info(f"产品创建成功: {case_data['case_name']}")
                
                # 清理：删除创建的产品
                try:
                    product_id = result['data']['id']
                    authenticated_user_api.delete_product(product_id)
                except:
                    pass
            else:
                # 无效用例
                with pytest.raises(AssertionError):
                    authenticated_user_api.create_product(case_data['product_data'])
                logger.info(f"产品创建失败符合预期: {case_data['case_name']}")


@allure.feature("产品管理")
@allure.story("数据驱动-产品查询")
class TestProductQueryDataDriven:
    """产品查询数据驱动测试"""
    
    @pytest.mark.regression
    @pytest.mark.parametrize("case_data", DataLoader.get_test_data("data/test_data.yaml", "product_query"))
    @allure.title("产品查询 - {case_data[case_name]}")
    @allure.description("使用数据驱动测试产品查询功能")
    def test_query_product_data_driven(self, authenticated_user_api, case_data):
        """
        数据驱动测试产品查询
        
        Args:
            authenticated_user_api: 已认证的产品API对象
            case_data: 测试用例数据
        """
        with allure.step(f"执行测试用例: {case_data['case_id']} - {case_data['case_name']}"):
            logger.info(f"测试数据: {case_data}")
            
            # 根据测试数据执行不同的查询
            if 'keyword' in case_data:
                # 搜索产品
                result = authenticated_user_api.search_products(
                    keyword=case_data['keyword'],
                    page=case_data.get('page', 1),
                    page_size=case_data.get('page_size', 20)
                )
            elif 'category_id' in case_data:
                # 按分类查询
                result = authenticated_user_api.get_product_list(
                    category_id=case_data['category_id'],
                    page=case_data.get('page', 1),
                    page_size=case_data.get('page_size', 20)
                )
            else:
                # 普通列表查询
                result = authenticated_user_api.get_product_list(
                    page=case_data.get('page', 1),
                    page_size=case_data.get('page_size', 20)
                )
            
            # 验证结果
            ResponseValidator.validate_response_code(result, 0)
            logger.info(f"产品查询成功: {case_data['case_name']}")
