"""
API密钥安全管理工具
提供多种API密钥隐藏和安全访问方法
"""
import os
import base64
import hashlib
from typing import Dict, Optional
import json

class APIKeyManager:
    """API密钥管理器 - 提供安全存储和访问"""
    
    def __init__(self):
        self.encoded_file = "keys.encoded"
    
    def _simple_encode(self, text: str) -> str:
        """简单编码（Base64 + XOR）"""
        # 先转base64
        encoded = base64.b64encode(text.encode()).decode()
        # 再异或加密
        result = ""
        for i, char in enumerate(encoded):
            result += chr(ord(char) ^ (i % 7 + 1))  # 简单异或
        # 再base64一次
        return base64.b64encode(result.encode('latin-1')).decode()
    
    def _simple_decode(self, encoded_text: str) -> str:
        """简单解码"""
        try:
            # 反向操作
            # 先解第二次base64
            decoded = base64.b64decode(encoded_text.encode()).decode('latin-1')
            # 反向异或
            result = ""
            for i, char in enumerate(decoded):
                result += chr(ord(char) ^ (i % 7 + 1))
            # 解第一次base64
            return base64.b64decode(result.encode()).decode()
        except:
            return ""
    
    def encode_keys(self, api_keys: Dict[str, str]) -> None:
        """编码并存储API密钥"""
        encoded_keys = {}
        for key, value in api_keys.items():
            encoded_keys[key] = self._simple_encode(value)
        
        # 保存编码后的密钥
        with open(self.encoded_file, 'w') as file:
            json.dump(encoded_keys, file)
        
        print(f"API密钥已编码并保存到 {self.encoded_file}")
    
    def decode_keys(self) -> Dict[str, str]:
        """解码并返回API密钥"""
        if not os.path.exists(self.encoded_file):
            return {}
        
        try:
            with open(self.encoded_file, 'r') as file:
                encoded_keys = json.load(file)
            
            decoded_keys = {}
            for key, encoded_value in encoded_keys.items():
                decoded_keys[key] = self._simple_decode(encoded_value)
            
            return decoded_keys
        
        except Exception as e:
            print(f"解码API密钥失败: {e}")
            return {}
    
    def get_key(self, key_name: str) -> Optional[str]:
        """获取特定的API密钥"""
        keys = self.decode_keys()
        return keys.get(key_name)
    
    def mask_key(self, api_key: str, show_chars: int = 4) -> str:
        """遮蔽API密钥，只显示前几位和后几位"""
        if not api_key or len(api_key) < show_chars * 2:
            return "****"
        
        visible_start = api_key[:show_chars]
        visible_end = api_key[-show_chars:]
        masked_middle = "*" * (len(api_key) - show_chars * 2)
        
        return f"{visible_start}{masked_middle}{visible_end}"

    def mask_key(self, api_key: str, show_chars: int = 4) -> str:
        """遮蔽API密钥，只显示前几位和后几位"""
        if not api_key or len(api_key) < show_chars * 2:
            return "****"
        
        visible_start = api_key[:show_chars]
        visible_end = api_key[-show_chars:]
        masked_middle = "*" * (len(api_key) - show_chars * 2)
        
        return f"{visible_start}{masked_middle}{visible_end}"

def setup_encoded_keys():
    """设置编码的API密钥"""
    manager = APIKeyManager()
    
    # ⚠️ 安全提示：请勿在代码中硬编码API密钥
    # 使用环境变量或从.env文件加载
    current_keys = {
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY", ""),
        "WEATHER_API_KEY": os.getenv("WEATHER_API_KEY", ""),
        "SERPAPI_KEY": os.getenv("SERPAPI_KEY", "")
    }
    
    # 编码存储
    manager.encode_keys(current_keys)
    
    # 验证解码
    print("\n验证编码的密钥:")
    for key_name in current_keys.keys():
        decoded_key = manager.get_key(key_name)
        masked_key = manager.mask_key(decoded_key)
        print(f"{key_name}: {masked_key}")
    
    return manager

if __name__ == "__main__":
    setup_encoded_keys()
