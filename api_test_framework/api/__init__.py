"""
API模块
包含所有业务API类
"""
from .base_api import BaseAPI
from .user_api import UserAPI
from .product_api import ProductAPI

__all__ = ['BaseAPI', 'UserAPI', 'ProductAPI']
