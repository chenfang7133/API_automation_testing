"""
基础API类
所有API类的基类，提供通用功能
"""
from typing import Dict, Any, Optional
from loguru import logger

from ..core import HttpClient


class BaseAPI:
    """API基类"""
    
    def __init__(self, client: Optional[HttpClient] = None):
        """
        初始化API对象
        
        Args:
            client: HTTP客户端，默认使用全局客户端
        """
        self.client = client or HttpClient()
        self._token: Optional[str] = None
    
    def login(self, username: str, password: str) -> str:
        """
        登录获取Token（子类需实现）
        
        Args:
            username: 用户名
            password: 密码
            
        Returns:
            认证Token
        """
        raise NotImplementedError("子类必须实现login方法")
    
    def set_token(self, token: str):
        """
        设置认证Token
        
        Args:
            token: 认证Token
        """
        self._token = token
        self.client.set_token(token)
        logger.info(f"API对象已设置Token: {token[:20]}...")
    
    def get_token(self) -> Optional[str]:
        """获取当前Token"""
        return self._token
    
    def clear_token(self):
        """清除认证Token"""
        self._token = None
        self.client.clear_token()
        logger.info("API对象已清除Token")
    
    def _handle_response(self, response, expected_status: int = 200) -> Dict[str, Any]:
        """
        处理响应数据
        
        Args:
            response: Response对象
            expected_status: 期望的HTTP状态码
            
        Returns:
            响应JSON数据
            
        Raises:
            AssertionError: 状态码不符合预期
        """
        assert response.status_code == expected_status, \
            f"状态码不符合预期: 期望 {expected_status}, 实际 {response.status_code}, 响应: {response.text}"
        
        try:
            return response.json()
        except Exception as e:
            logger.error(f"解析响应JSON失败: {str(e)}")
            raise
