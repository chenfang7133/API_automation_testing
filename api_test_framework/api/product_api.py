"""
产品相关API
示例：产品查询、创建、更新、删除等接口
"""
from typing import Dict, Any, Optional, List
from loguru import logger

from .base_api import BaseAPI


class ProductAPI(BaseAPI):
    """产品API类"""
    
    def __init__(self, client=None):
        super().__init__(client)
        self.base_endpoint = "api/v1/products"
    
    def create_product(self, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        创建产品
        
        Args:
            product_data: 产品数据
            
        Returns:
            创建的产品信息
        """
        logger.info(f"创建产品: {product_data.get('name', 'Unknown')}")
        
        response = self.client.post(
            self.base_endpoint,
            json_data=product_data
        )
        
        return self._handle_response(response, 201)
    
    def get_product(self, product_id: int) -> Dict[str, Any]:
        """
        获取产品详情
        
        Args:
            product_id: 产品ID
            
        Returns:
            产品详情
        """
        logger.info(f"获取产品详情: {product_id}")
        
        response = self.client.get(f"{self.base_endpoint}/{product_id}")
        return self._handle_response(response, 200)
    
    def get_product_list(
        self,
        category_id: Optional[int] = None,
        page: int = 1,
        page_size: int = 20,
        sort: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        获取产品列表
        
        Args:
            category_id: 分类ID
            page: 页码
            page_size: 每页数量
            sort: 排序方式
            
        Returns:
            产品列表
        """
        logger.info(f"获取产品列表: page={page}, page_size={page_size}")
        
        params = {
            "page": page,
            "page_size": page_size
        }
        
        if category_id:
            params["category_id"] = category_id
        if sort:
            params["sort"] = sort
        
        response = self.client.get(self.base_endpoint, params=params)
        return self._handle_response(response, 200)
    
    def update_product(self, product_id: int, product_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        更新产品信息
        
        Args:
            product_id: 产品ID
            product_data: 更新的产品数据
            
        Returns:
            更新后的产品信息
        """
        logger.info(f"更新产品: {product_id}")
        
        response = self.client.put(
            f"{self.base_endpoint}/{product_id}",
            json_data=product_data
        )
        
        return self._handle_response(response, 200)
    
    def delete_product(self, product_id: int) -> Dict[str, Any]:
        """
        删除产品
        
        Args:
            product_id: 产品ID
            
        Returns:
            删除结果
        """
        logger.info(f"删除产品: {product_id}")
        
        response = self.client.delete(f"{self.base_endpoint}/{product_id}")
        return self._handle_response(response, 204)
    
    def search_products(self, keyword: str, page: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        搜索产品
        
        Args:
            keyword: 搜索关键词
            page: 页码
            page_size: 每页数量
            
        Returns:
            搜索结果
        """
        logger.info(f"搜索产品: {keyword}")
        
        response = self.client.get(
            f"{self.base_endpoint}/search",
            params={
                "keyword": keyword,
                "page": page,
                "page_size": page_size
            }
        )
        
        return self._handle_response(response, 200)
