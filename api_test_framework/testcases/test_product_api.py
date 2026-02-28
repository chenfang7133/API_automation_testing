"""
产品API测试用例
包含产品创建、查询、更新、删除等测试
"""
import pytest
import allure
from loguru import logger

from ..api import ProductAPI
from ..utils import ResponseValidator, faker


@allure.feature("产品管理")
@allure.story("产品创建")
class TestProductCreate:
    """产品创建测试类"""
    
    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("创建产品成功")
    @allure.description("使用有效数据创建产品")
    def test_create_product_success(self, authenticated_user_api, test_product_data):
        """测试创建产品成功"""
        with allure.step("创建产品"):
            result = authenticated_user_api.create_product(test_product_data)
        
        with allure.step("验证创建结果"):
            ResponseValidator.validate_response_code(result, 0)
            ResponseValidator.validate_response_structure(result['data'], ['id', 'name', 'price'])
            assert result['data']['name'] == test_product_data['name']
            logger.info(f"产品创建成功，ID: {result['data']['id']}")
    
    @pytest.mark.regression
    @allure.title("产品名称为空")
    @allure.description("产品名称为空时创建产品")
    def test_create_product_with_empty_name(self, authenticated_user_api):
        """测试产品名称为空"""
        with allure.step("创建名称为空的产品"):
            product_data = faker.generate_product_data()
            product_data['name'] = ""
            
            with pytest.raises(AssertionError) as exc_info:
                authenticated_user_api.create_product(product_data)
        
        with allure.step("验证错误信息"):
            assert "400" in str(exc_info.value)
    
    @pytest.mark.regression
    @allure.title("价格为负数")
    @allure.description("价格为负数时创建产品")
    def test_create_product_with_negative_price(self, authenticated_user_api):
        """测试价格为负数"""
        with allure.step("创建价格为负数的产品"):
            product_data = faker.generate_product_data()
            product_data['price'] = -10.0
            
            with pytest.raises(AssertionError) as exc_info:
                authenticated_user_api.create_product(product_data)
        
        with allure.step("验证错误信息"):
            assert "400" in str(exc_info.value)


@allure.feature("产品管理")
@allure.story("产品查询")
class TestProductQuery:
    """产品查询测试类"""
    
    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("获取产品详情")
    @allure.description("根据产品ID获取产品详情")
    def test_get_product_detail(self, authenticated_user_api, created_product):
        """测试获取产品详情"""
        with allure.step("获取产品详情"):
            result = authenticated_user_api.get_product(created_product)
        
        with allure.step("验证响应数据"):
            ResponseValidator.validate_response_code(result, 0)
            ResponseValidator.validate_response_structure(result['data'], ['id', 'name', 'price', 'stock'])
            assert result['data']['id'] == created_product
            logger.info(f"产品详情: {result['data']}")
    
    @pytest.mark.smoke
    @allure.title("获取产品列表")
    @allure.description("分页获取产品列表")
    def test_get_product_list(self, authenticated_user_api):
        """测试获取产品列表"""
        with allure.step("获取产品列表"):
            result = authenticated_user_api.get_product_list(page=1, page_size=20)
        
        with allure.step("验证响应数据"):
            ResponseValidator.validate_response_code(result, 0)
            ResponseValidator.validate_response_structure(result['data'], ['total', 'items'])
            assert isinstance(result['data']['items'], list)
            logger.info(f"产品总数: {result['data']['total']}")
    
    @pytest.mark.regression
    @allure.title("按分类查询产品")
    @allure.description("根据分类ID查询产品列表")
    def test_get_products_by_category(self, authenticated_user_api):
        """测试按分类查询产品"""
        with allure.step("查询分类1的产品"):
            result = authenticated_user_api.get_product_list(category_id=1, page=1, page_size=20)
        
        with allure.step("验证响应数据"):
            ResponseValidator.validate_response_code(result, 0)
            logger.info(f"分类1产品数量: {len(result['data']['items'])}")
    
    @pytest.mark.regression
    @allure.title("搜索产品")
    @allure.description("根据关键词搜索产品")
    def test_search_products(self, authenticated_user_api):
        """测试搜索产品"""
        with allure.step("搜索关键词'测试'"):
            result = authenticated_user_api.search_products(keyword="测试", page=1, page_size=20)
        
        with allure.step("验证响应数据"):
            ResponseValidator.validate_response_code(result, 0)
            logger.info(f"搜索结果数量: {len(result['data']['items'])}")


@allure.feature("产品管理")
@allure.story("产品更新")
class TestProductUpdate:
    """产品更新测试类"""
    
    @pytest.mark.regression
    @allure.title("更新产品信息")
    @allure.description("更新产品的名称和价格")
    def test_update_product(self, authenticated_user_api, created_product):
        """测试更新产品信息"""
        with allure.step("更新产品信息"):
            update_data = {
                "name": "更新后的产品名称",
                "price": 199.99
            }
            result = authenticated_user_api.update_product(created_product, update_data)
        
        with allure.step("验证更新结果"):
            ResponseValidator.validate_response_code(result, 0)
            assert result['data']['name'] == update_data['name']
            assert result['data']['price'] == update_data['price']
            logger.info(f"产品更新成功: {result['data']}")


@allure.feature("产品管理")
@allure.story("产品删除")
class TestProductDelete:
    """产品删除测试类"""
    
    @pytest.mark.regression
    @allure.title("删除产品")
    @allure.description("删除指定产品")
    def test_delete_product(self, authenticated_user_api, test_product_data):
        """测试删除产品"""
        with allure.step("创建测试产品"):
            create_result = authenticated_user_api.create_product(test_product_data)
            product_id = create_result['data']['id']
        
        with allure.step("删除产品"):
            result = authenticated_user_api.delete_product(product_id)
        
        with allure.step("验证删除结果"):
            # 删除成功通常返回204或200
            assert result is None or result.get('code') == 0
            logger.info(f"产品删除成功，ID: {product_id}")
