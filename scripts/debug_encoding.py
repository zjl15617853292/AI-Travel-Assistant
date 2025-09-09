"""
调试API密钥编码解码
"""
import json
import base64

def debug_encoding():
    """调试编码解码过程"""
    
    # 读取编码文件
    with open("keys.encoded", 'r') as file:
        encoded_keys = json.load(file)
    
    print("编码的密钥:")
    for key, value in encoded_keys.items():
        print(f"{key}: {value[:20]}...")
    
    # 测试解码
    def simple_decode(encoded_text: str) -> str:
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
        except Exception as e:
            print(f"解码失败: {e}")
            return ""
    
    print(f"\n解码测试:")
    for key, encoded_value in encoded_keys.items():
        decoded = simple_decode(encoded_value)
        if decoded:
            print(f"{key}: {decoded[:10]}...{decoded[-10:]}")
        else:
            print(f"{key}: 解码失败")

if __name__ == "__main__":
    debug_encoding()
