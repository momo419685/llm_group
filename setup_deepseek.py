#!/usr/bin/env python3
"""
DeepSeek设置和测试脚本
"""

import os
import sys
from pathlib import Path

def create_env_file():
    """创建.env文件"""
    
    env_content = """# DeepSeek模型配置
LLM_PROVIDER=deepseek
LLM_MODEL=deepseek-chat
SUPERVISOR_MODEL=deepseek-chat
DEEPSEEK_API_KEY=sk-b4b96b729868492c9c2d288d7fa1e486
DEEPSEEK_BASE_URL=https://api.deepseek.com/v1

# 温度设置
LLM_TEMPERATURE=0
SUPERVISOR_TEMPERATURE=0.7

# 其他API密钥（如果需要）
FMP_API_KEY=your_fmp_api_key_here
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key_here
"""
    
    env_file = Path(".env")
    if not env_file.exists():
        with open(env_file, 'w') as f:
            f.write(env_content)
        print("✅ 创建了 .env 文件")
    else:
        print("✅ .env 文件已存在")
    
    return env_file.exists()

def install_dependencies():
    """安装依赖"""
    
    print("安装依赖包...")
    
    try:
        import subprocess
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ 依赖安装成功")
            return True
        else:
            print(f"❌ 依赖安装失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 依赖安装失败: {e}")
        return False

def test_imports():
    """测试导入"""
    
    print("测试导入...")
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv 导入成功")
        
        from langchain_openai import ChatOpenAI
        print("✅ langchain-openai 导入成功")
        
        from langchain_google_genai import ChatGoogleGenerativeAI
        print("✅ langchain-google-genai 导入成功")
        
        return True
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False

def test_deepseek_config():
    """测试DeepSeek配置"""
    
    print("测试DeepSeek配置...")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        api_key = os.getenv("DEEPSEEK_API_KEY")
        provider = os.getenv("LLM_PROVIDER")
        
        if not api_key:
            print("❌ DEEPSEEK_API_KEY not found")
            return False
        
        if provider != "deepseek":
            print("❌ LLM_PROVIDER not set to deepseek")
            return False
        
        print("✅ 配置正确")
        return True
        
    except Exception as e:
        print(f"❌ 配置测试失败: {e}")
        return False

def show_next_steps():
    """显示下一步操作"""
    
    print("\n=== 下一步操作 ===")
    print("1. 充值DeepSeek账户：")
    print("   访问 https://platform.deepseek.com/")
    print("   登录你的账户并充值")
    print()
    print("2. 运行测试：")
    print("   python test_deepseek_simple.py")
    print()
    print("3. 运行完整分析：")
    print("   python main.py --ticker AAPL")
    print()
    print("4. 如果遇到问题，检查：")
    print("   - API密钥是否正确")
    print("   - 账户余额是否充足")
    print("   - 网络连接是否正常")

def main():
    """主函数"""
    
    print("DeepSeek设置脚本")
    print("=" * 50)
    
    # 创建.env文件
    if not create_env_file():
        print("❌ 无法创建.env文件")
        return
    
    # 安装依赖
    if not install_dependencies():
        print("❌ 依赖安装失败")
        return
    
    # 测试导入
    if not test_imports():
        print("❌ 导入测试失败")
        return
    
    # 测试配置
    if not test_deepseek_config():
        print("❌ 配置测试失败")
        return
    
    print("\n🎉 DeepSeek设置完成！")
    show_next_steps()

if __name__ == "__main__":
    main()

