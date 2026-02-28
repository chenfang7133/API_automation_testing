"""
用户相关API
示例：用户登录、注册、信息查询等接口
"""
from typing import Dict, Any, Optional, List
from loguru import logger

from .base_api import BaseAPI


class UserAPI(BaseAPI):
    """用户API类"""
    
    def __init__(self, client=None):
        super().__init__(client)
        self.base_endpoint = "api/v1/users"
    
    def login(self, username: str, password: str) -> str:
        """
        用户登录
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            认证Token
        """
        logger.info(f"用户登录: {username}")
        
        response = self.client.post(
            f"{self.base_endpoint}/login",
            json_data={
                "username": username,
                "password": password
            }
        )
        
        data = self._handle_response(response, 200)
        token = data.get('data', {}).get('token')
        
        if token:
            self.set_token(token)
        
        return token
    
    def register(self, username: str, password: str, email: str) -> Dict[str, Any]:
        """
        用户注册
        
        Args:
            username: 用户名
            password: 密码
            email: 邮箱
            
        Returns:
            注册结果
        """
        logger.info(f"用户注册: {username}")
        
        response = self.client.post(
            f"{self.base_endpoint}/register",
            json_data={
                "username": username,
                "password": password,
                "email": email
            }
        )
        
        return self._handle_response(response, 201)
    
    def get_user_info(self, user_id: Optional[int] = None) -> Dict[str, Any]:
        """
        获取用户信息
        
        Args:
            user_id: 用户ID，不传则获取当前用户信息
            
        Returns:
            用户信息
        """
        endpoint = f"{self.base_endpoint}/me"
        if user_id:
            endpoint = f"{self.base_endpoint}/{user_id}"
        
        logger.info(f"获取用户信息: {user_id or '当前用户'}")
        
        response = self.client.get(endpoint)
        return self._handle_response(response, 200)
    
    def update_user_info(self, user_id: int, **kwargs) -> Dict[str, Any]:
        """
        更新用户信息
        
        Args:
            user_id: 用户ID
            **kwargs: 要更新的字段
            
        Returns:
            更新后的用户信息
        """
        logger.info(f"更新用户信息: {user_id}")
        
        response = self.client.put(
            f"{self.base_endpoint}/{user_id}",
            json_data=kwargs
        )
        
        return self._handle_response(response, 200)
    
    def delete_user(self, user_id: int) -> Dict[str, Any]:
        """
        删除用户
        
        Args:
            user_id: 用户ID
            
        Returns:
            删除结果
        """
        logger.info(f"删除用户: {user_id}")
        
        response = self.client.delete(f"{self.base_endpoint}/{user_id}")
        return self._handle_response(response, 204)
    
    def get_user_list(self, page: int = 1, page_size: int = 20) -> Dict[str, Any]:
        """
        获取用户列表
        
        Args:
            page: 页码
            page_size: 每页数量
            
        Returns:
            用户列表
        """
        logger.info(f"获取用户列表: page={page}, page_size={page_size}")
        
        response = self.client.get(
            self.base_endpoint,
            params={
                "page": page,
                "page_size": page_size
            }
        )
        
        return self._handle_response(response, 200)
