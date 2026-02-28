"""
测试数据生成工具
基于faker库生成随机测试数据
"""
from faker import Faker
from typing import Dict, Any
import random


class FakerUtils:
    """测试数据生成器"""
    
    def __init__(self, locale: str = 'zh_CN'):
        """
        初始化Faker
        
        Args:
            locale: 语言环境，默认中文
        """
        self.faker = Faker(locale)
    
    def generate_username(self) -> str:
        """生成随机用户名"""
        return self.faker.user_name()
    
    def generate_email(self) -> str:
        """生成随机邮箱"""
        return self.faker.email()
    
    def generate_phone(self) -> str:
        """生成随机手机号"""
        return self.faker.phone_number()
    
    def generate_password(self, length: int = 12) -> str:
        """
        生成随机密码
        
        Args:
            length: 密码长度
            
        Returns:
            随机密码
        """
        return self.faker.password(length=length)
    
    def generate_name(self) -> str:
        """生成随机姓名"""
        return self.faker.name()
    
    def generate_address(self) -> str:
        """生成随机地址"""
        return self.faker.address()
    
    def generate_company(self) -> str:
        """生成随机公司名"""
        return self.faker.company()
    
    def generate_id_card(self) -> str:
        """生成随机身份证号"""
        return self.faker.ssn()
    
    def generate_credit_card(self) -> str:
        """生成随机信用卡号"""
        return self.faker.credit_card_number()
    
    def generate_date(self, start_year: int = 2020, end_year: int = 2025) -> str:
        """
        生成随机日期
        
        Args:
            start_year: 起始年份
            end_year: 结束年份
            
        Returns:
            日期字符串
        """
        return self.faker.date_between(start_date=f'{start_year}-01-01', end_date=f'{end_year}-12-31')
    
    def generate_datetime(self) -> str:
        """生成随机日期时间"""
        return self.faker.date_time_this_year().strftime('%Y-%m-%d %H:%M:%S')
    
    def generate_number(self, min_val: int = 1, max_val: int = 1000) -> int:
        """
        生成随机数字
        
        Args:
            min_val: 最小值
            max_val: 最大值
            
        Returns:
            随机整数
        """
        return random.randint(min_val, max_val)
    
    def generate_float(self, min_val: float = 0.0, max_val: float = 1000.0, decimals: int = 2) -> float:
        """
        生成随机浮点数
        
        Args:
            min_val: 最小值
            max_val: 最大值
            decimals: 小数位数
            
        Returns:
            随机浮点数
        """
        return round(random.uniform(min_val, max_val), decimals)
    
    def generate_text(self, max_nb_chars: int = 200) -> str:
        """
        生成随机文本
        
        Args:
            max_nb_chars: 最大字符数
            
        Returns:
            随机文本
        """
        return self.faker.text(max_nb_chars=max_nb_chars)
    
    def generate_sentence(self, nb_words: int = 10) -> str:
        """
        生成随机句子
        
        Args:
            nb_words: 单词数量
            
        Returns:
            随机句子
        """
        return self.faker.sentence(nb_words=nb_words)
    
    def generate_paragraph(self, nb_sentences: int = 3) -> str:
        """
        生成随机段落
        
        Args:
            nb_sentences: 句子数量
            
        Returns:
            随机段落
        """
        return self.faker.paragraph(nb_sentences=nb_sentences)
    
    def generate_url(self) -> str:
        """生成随机URL"""
        return self.faker.url()
    
    def generate_ip(self) -> str:
        """生成随机IP地址"""
        return self.faker.ipv4()
    
    def generate_user_data(self) -> Dict[str, Any]:
        """
        生成完整的用户数据
        
        Returns:
            用户数据字典
        """
        return {
            'username': self.generate_username(),
            'password': self.generate_password(),
            'email': self.generate_email(),
            'phone': self.generate_phone(),
            'name': self.generate_name(),
            'address': self.generate_address()
        }
    
    def generate_product_data(self) -> Dict[str, Any]:
        """
        生成完整的产品数据
        
        Returns:
            产品数据字典
        """
        return {
            'name': f"产品-{self.generate_number(1000, 9999)}",
            'description': self.generate_paragraph(),
            'price': self.generate_float(10.0, 1000.0),
            'category_id': self.generate_number(1, 10),
            'stock': self.generate_number(1, 1000)
        }


# 全局实例
faker = FakerUtils()
