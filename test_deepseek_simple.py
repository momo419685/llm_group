#!/usr/bin/env python3
"""
简单的DeepSeek配置测试脚本（不需要网络连接）
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_deepseek_config():
    """测试DeepSeek配置"""
    
    print("=== DeepSeek配置测试 ===\n")
    
    # 检查环境变量
    provider = os.getenv("LLM_PROVIDER", "google")
    model = os.getenv("LLM_MODEL", "gemini-1.5-flash")
    supervisor_model = os.getenv("SUPERVISOR_MODEL", "gemini-1.5-pro")
    api_key = os.getenv("DEEPSEEK_API_KEY")
    base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
    
    print(f"✅ Provider: {provider}")
    print(f"✅ Model: {model}")
    print(f"✅ Supervisor Model: {supervisor_model}")
    print(f"✅ Base URL: {base_url}")
    
    if api_key:
        print(f"✅ API Key: {api_key[:10]}...")
        print("✅ 配置完整！")
        
        # 测试导入
        try:
            from langchain_openai import ChatOpenAI
            print("✅ langchain_openai 导入成功")
            
            # 创建客户端（不实际调用）
            llm = ChatOpenAI(
                model="deepseek-chat",
                openai_api_key=api_key,
                openai_api_base=base_url,
                temperature=0
            )
            print("✅ DeepSeek客户端创建成功")
            
            return True
            
        except ImportError as e:
            print(f"❌ 导入失败: {e}")
            print("请运行: pip install langchain-openai")
            return False
        except Exception as e:
            print(f"❌ 客户端创建失败: {e}")
            return False
    else:
        print("❌ DEEPSEEK_API_KEY not found")
        print("请设置环境变量或创建 .env 文件")
        return False

def show_config_instructions():
    """显示配置说明"""
    
    print("\n=== 配置说明 ===")
    print("1. 创建 .env 文件，内容如下：")
    print("""
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-chat
DEEPSEEK_API_KEY=sk-b4b96b729868492c9c2d288d7fa1e486
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
LLM_TEMPERATURE=0
SUPERVISOR_TEMPERATURE=0.7
""")
    
    print("2. 或者直接设置环境变量：")
    print("export DEEPSEEK_API_KEY=sk-b4b96b729868492c9c2d288d7fa1e486")
    print("export LLM_PROVIDER=deepseek")
    print("export LLM_MODEL=deepseek-chat")
    print("export SUPERVISOR_MODEL=deepseek-chat")
    
    print("\n3. 安装依赖：")
    print("pip install -r requirements.txt")
    
    print("\n4. 运行测试：")
    print("python test_deepseek_simple.py")

def main():
    """主函数"""
    
    print("DeepSeek配置测试（无需网络连接）")
    print("=" * 50)
    
    if test_deepseek_config():
        print("\n🎉 DeepSeek配置正确！")
        print("注意：如果遇到 'Insufficient Balance' 错误，")
        print("请到 https://platform.deepseek.com/ 充值账户")
    else:
        print("\n❌ 配置有问题")
        show_config_instructions()

if __name__ == "__main__":
    main()

