"""
HTTP客户端封装
基于requests库，提供统一的HTTP请求接口
"""
import json
import time
from typing import Dict, Any, Optional, Union
from requests import Session, Response
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from loguru import logger

from ..config import config


class HttpClient:
    """HTTP客户端 - 封装requests库"""
    
    def __init__(self, base_url: Optional[str] = None):
        """
        初始化HTTP客户端
        
        Args:
            base_url: 基础URL，默认从配置文件读取
        """
        self.base_url = base_url or config.base_url
        self.session = self._create_session()
        self.timeout = config.timeout
        self._token: Optional[str] = None
        
    def _create_session(self) -> Session:
        """
        创建Session对象，配置重试策略
        
        Returns:
            配置好的Session对象
        """
        session = Session()
        
        # 配置重试策略
        retry_strategy = Retry(
            total=config.retry,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "OPTIONS", "POST", "PUT", "DELETE", "PATCH"]
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        # 设置默认请求头
        session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'API-Test-Framework/1.0'
        })
        
        return session
    
    def set_token(self, token: str):
        """
        设置认证Token
        
        Args:
            token: 认证Token
        """
        self._token = token
        self.session.headers.update({
            'Authorization': f'Bearer {token}'
        })
        logger.info(f"已设置认证Token: {token[:20]}...")
    
    def clear_token(self):
        """清除认证Token"""
        self._token = None
        if 'Authorization' in self.session.headers:
            del self.session.headers['Authorization']
        logger.info("已清除认证Token")
    
    def _build_url(self, endpoint: str) -> str:
        """
        构建完整的URL
        
        Args:
            endpoint: 接口端点
            
        Returns:
            完整的URL
        """
        # 移除endpoint开头的斜杠
        endpoint = endpoint.lstrip('/')
        # 移除base_url末尾的斜杠
        base_url = self.base_url.rstrip('/')
        
        return f"{base_url}/{endpoint}"
    
    def _log_request(self, method: str, url: str, **kwargs):
        """记录请求日志"""
        logger.info(f"请求: {method.upper()} {url}")
        if 'params' in kwargs:
            logger.debug(f"请求参数: {kwargs['params']}")
        if 'json' in kwargs:
            logger.debug(f"请求体: {json.dumps(kwargs['json'], ensure_ascii=False, indent=2)}")
        if 'data' in kwargs:
            logger.debug(f"请求体: {kwargs['data']}")
    
    def _log_response(self, response: Response, start_time: float):
        """记录响应日志"""
        duration = time.time() - start_time
        logger.info(
            f"响应: {response.status_code} | "
            f"耗时: {duration:.3f}s | "
            f"大小: {len(response.content)} bytes"
        )
        try:
            logger.debug(f"响应体: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
        except:
            logger.debug(f"响应体: {response.text[:500]}")
    
    def request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        files: Optional[Dict[str, Any]] = None,
        timeout: Optional[int] = None,
        **kwargs
    ) -> Response:
        """
        发送HTTP请求
        
        Args:
            method: 请求方法 (GET/POST/PUT/DELETE/PATCH)
            endpoint: 接口端点
            params: URL查询参数
            json_data: JSON请求体
            data: 表单数据
            headers: 请求头
            files: 上传文件
            timeout: 超时时间
            **kwargs: 其他requests参数
            
        Returns:
            Response对象
        """
        url = self._build_url(endpoint)
        timeout = timeout or self.timeout
        
        # 合并请求头
        request_headers = {}
        if headers:
            request_headers.update(headers)
        
        # 记录请求日志
        self._log_request(method, url, params=params, json=json_data, data=data)
        
        # 发送请求
        start_time = time.time()
        try:
            response = self.session.request(
                method=method.upper(),
                url=url,
                params=params,
                json=json_data,
                data=data,
                headers=request_headers,
                files=files,
                timeout=timeout,
                **kwargs
            )
        except Exception as e:
            logger.error(f"请求失败: {str(e)}")
            raise
        
        # 记录响应日志
        self._log_response(response, start_time)
        
        return response
    
    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> Response:
        """发送GET请求"""
        return self.request('GET', endpoint, params=params, **kwargs)
    
    def post(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        **kwargs
    ) -> Response:
        """发送POST请求"""
        return self.request('POST', endpoint, json_data=json_data, data=data, **kwargs)
    
    def put(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        **kwargs
    ) -> Response:
        """发送PUT请求"""
        return self.request('PUT', endpoint, json_data=json_data, data=data, **kwargs)
    
    def delete(
        self,
        endpoint: str,
        **kwargs
    ) -> Response:
        """发送DELETE请求"""
        return self.request('DELETE', endpoint, **kwargs)
    
    def patch(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        **kwargs
    ) -> Response:
        """发送PATCH请求"""
        return self.request('PATCH', endpoint, json_data=json_data, data=data, **kwargs)
    
    def close(self):
        """关闭Session"""
        self.session.close()
        logger.info("HTTP客户端已关闭")
    
    def __enter__(self):
        """上下文管理器入口"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.close()


# 全局HTTP客户端实例
http_client = HttpClient()
