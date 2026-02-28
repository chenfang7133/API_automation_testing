"""
数据加载工具
支持从YAML/JSON文件加载测试数据
"""
import yaml
import json
from pathlib import Path
from typing import Dict, Any, List, Union
from loguru import logger


class DataLoader:
    """数据加载器"""
    
    @staticmethod
    def load_yaml(file_path: Union[str, Path]) -> Dict[str, Any]:
        """
        加载YAML文件
        
        Args:
            file_path: YAML文件路径
            
        Returns:
            解析后的数据字典
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
        
        logger.info(f"成功加载YAML文件: {file_path}")
        return data
    
    @staticmethod
    def load_json(file_path: Union[str, Path]) -> Dict[str, Any]:
        """
        加载JSON文件
        
        Args:
            file_path: JSON文件路径
            
        Returns:
            解析后的数据字典
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        logger.info(f"成功加载JSON文件: {file_path}")
        return data
    
    @staticmethod
    def get_test_data(file_path: Union[str, Path], data_key: str) -> List[Dict[str, Any]]:
        """
        获取测试数据
        
        Args:
            file_path: 数据文件路径
            data_key: 数据键名
            
        Returns:
            测试数据列表
        """
        file_path = Path(file_path)
        
        # 根据文件扩展名选择加载方式
        if file_path.suffix in ['.yaml', '.yml']:
            data = DataLoader.load_yaml(file_path)
        elif file_path.suffix == '.json':
            data = DataLoader.load_json(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {file_path.suffix}")
        
        test_data = data.get(data_key, [])
        logger.info(f"获取测试数据: {data_key}, 共 {len(test_data)} 条")
        
        return test_data
    
    @staticmethod
    def load_schema(file_path: Union[str, Path]) -> Dict[str, Any]:
        """
        加载JSON Schema文件
        
        Args:
            file_path: Schema文件路径
            
        Returns:
            Schema字典
        """
        return DataLoader.load_json(file_path)
