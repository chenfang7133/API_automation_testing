"""
日志配置工具
基于loguru的日志管理
"""
import sys
from pathlib import Path
from loguru import logger

from ..config import config


def setup_logger():
    """配置日志系统"""
    
    # 移除默认的handler
    logger.remove()
    
    # 获取日志配置
    log_config = config.logging_config
    log_level = log_config.get('level', 'INFO')
    log_format = log_config.get('format', '{time:YYYY-MM-DD HH:mm:ss} | {level} | {name}:{function}:{line} - {message}')
    log_rotation = log_config.get('rotation', '100 MB')
    log_retention = log_config.get('retention', '30 days')
    log_path = log_config.get('path', 'logs/test.log')
    
    # 确保日志目录存在
    log_file = Path(log_path)
    log_file.parent.mkdir(parents=True, exist_ok=True)
    
    # 添加控制台输出
    logger.add(
        sys.stdout,
        format=log_format,
        level=log_level,
        colorize=True
    )
    
    # 添加文件输出
    logger.add(
        log_file,
        format=log_format,
        level=log_level,
        rotation=log_rotation,
        retention=log_retention,
        encoding='utf-8'
    )
    
    logger.info("日志系统初始化完成")
    return logger


# 初始化日志
setup_logger()
