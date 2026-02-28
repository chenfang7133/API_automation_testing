"""
配置管理模块
提供统一的配置访问接口
"""
import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional


class ConfigManager:
    """配置管理器 - 单例模式"""
    
    _instance = None
    _config: Dict[str, Any] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._config is None:
            self._load_config()
    
    def _load_config(self):
        """加载配置文件"""
        config_path = Path(__file__).parent / "settings.yaml"
        
        if not config_path.exists():
            raise FileNotFoundError(f"配置文件不存在: {config_path}")
        
        with open(config_path, 'r', encoding='utf-8') as f:
            self._config = yaml.safe_load(f)
        
        # 支持通过环境变量覆盖配置
        self._apply_env_overrides()
    
    def _apply_env_overrides(self):
        """应用环境变量覆盖"""
        env = os.getenv('TEST_ENV', self._config.get('env', 'dev'))
        self._config['env'] = env
    
    @property
    def env(self) -> str:
        """获取当前环境"""
        return self._config.get('env', 'dev')
    
    @property
    def base_url(self) -> str:
        """获取当前环境的base_url"""
        return self._config['environments'][self.env]['base_url']
    
    @property
    def timeout(self) -> int:
        """获取超时时间"""
        return self._config['environments'][self.env]['timeout']
    
    @property
    def retry(self) -> int:
        """获取重试次数"""
        return self._config['environments'][self.env]['retry']
    
    @property
    def database(self) -> Dict[str, Any]:
        """获取数据库配置"""
        return self._config['environments'][self.env]['database']
    
    @property
    def redis(self) -> Dict[str, Any]:
        """获取Redis配置"""
        return self._config['environments'][self.env]['redis']
    
    @property
    def test_config(self) -> Dict[str, Any]:
        """获取测试配置"""
        return self._config.get('test', {})
    
    @property
    def logging_config(self) -> Dict[str, Any]:
        """获取日志配置"""
        return self._config.get('logging', {})
    
    @property
    def report_config(self) -> Dict[str, Any]:
        """获取报告配置"""
        return self._config.get('report', {})
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        keys = key.split('.')
        value = self._config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        
        return value if value is not None else default
    
    def get_env_config(self, env: str) -> Dict[str, Any]:
        """获取指定环境的配置"""
        return self._config['environments'].get(env, {})


# 全局配置实例
config = ConfigManager()
