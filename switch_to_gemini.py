#!/usr/bin/env python3
"""
切换到Gemini模型的配置脚本
"""

import os
from pathlib import Path

def create_gemini_env():
    """创建Gemini环境配置"""
    
    env_content = """# Gemini模型配置
LLM_PROVIDER=google
LLM_MODEL=gemini-1.5-flash
SUPERVISOR_MODEL=gemini-1.5-pro
GOOGLE_GENAI_API_KEY=your_google_api_key_here

# 温度设置
LLM_TEMPERATURE=0
SUPERVISOR_TEMPERATURE=0.7

# 其他API密钥（如果需要）
FMP_API_KEY=your_fmp_api_key_here
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key_here
"""
    
    # 创建.env文件
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ 已创建Gemini配置文件 (.env)")
    print("\n📝 请编辑.env文件，填入你的Google API Key:")
    print("   GOOGLE_GENAI_API_KEY=your_actual_google_api_key_here")
    
    return True

def show_gemini_setup_instructions():
    """显示Gemini设置说明"""
    
    print("\n" + "="*60)
    print("🔑 Google API Key 获取步骤")
    print("="*60)
    print("1. 访问: https://makersuite.google.com/app/apikey")
    print("2. 使用Google账号登录")
    print("3. 点击 'Create API Key'")
    print("4. 复制生成的API Key")
    print("5. 编辑.env文件，替换 'your_google_api_key_here'")
    
    print("\n" + "="*60)
    print("🚀 测试步骤")
    print("="*60)
    print("1. 配置API Key后运行:")
    print("   python test_model_config.py")
    print("\n2. 测试分析:")
    print("   python main.py --ticker AAPL --date 2024-06-15")
    print("\n3. 回测分析:")
    print("   python backtest.py --ticker AAPL --start-date 2024-01-01 --end-date 2024-06-30")

def main():
    """主函数"""
    
    print("🔄 切换到Gemini模型")
    print("="*50)
    
    # 创建配置文件
    if create_gemini_env():
        print("✅ 配置文件创建成功")
    else:
        print("❌ 配置文件创建失败")
        return
    
    # 显示设置说明
    show_gemini_setup_instructions()
    
    print("\n🎉 配置完成！现在可以开始使用Gemini模型了")

if __name__ == "__main__":
    main()

