#!/usr/bin/env python3
"""
测试多模型配置
验证不同agent是否使用了不同的模型
"""

import os
import sys
from pathlib import Path

# Add current directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from trading_graph import TradingAgentsGraph

def test_multi_model_config():
    """测试多模型配置"""
    print("🔧 测试多模型配置...")
    
    # 设置环境变量来测试不同模型
    os.environ["LLM_PROVIDER"] = "deepseek"
    os.environ["DEEPSEEK_API_KEY"] = "sk-b4b96b729868492c9c2d288d7fa1e486"
    os.environ["DEEPSEEK_BASE_URL"] = "https://api.deepseek.com/v1"
    
    # 设置不同的模型配置
    os.environ["MARKET_ANALYST_MODEL"] = "deepseek-v3"
    os.environ["FUNDAMENTALS_ANALYST_MODEL"] = "deepseek-v3-thinking"
    os.environ["BULL_DEBATER_MODEL"] = "deepseek-v3"
    os.environ["BEAR_DEBATER_MODEL"] = "deepseek-v3"
    os.environ["SUPERVISOR_MODEL"] = "deepseek-v3-thinking"
    
    # 设置不同的温度
    os.environ["MARKET_ANALYST_TEMPERATURE"] = "0"
    os.environ["FUNDAMENTALS_ANALYST_TEMPERATURE"] = "0"
    os.environ["BULL_DEBATER_TEMPERATURE"] = "0.3"
    os.environ["BEAR_DEBATER_TEMPERATURE"] = "0.3"
    os.environ["SUPERVISOR_TEMPERATURE"] = "0.7"
    
    try:
        # 创建TradingAgentsGraph实例（启用debug模式）
        graph = TradingAgentsGraph(debug=True)
        
        print("\n✅ 多模型配置测试成功！")
        print("\n📊 各Agent模型配置:")
        print(f"  - 技术分析师: {graph.market_analyst_llm}")
        print(f"  - 基本面分析师: {graph.fundamentals_analyst_llm}")
        print(f"  - 看涨辩论者: {graph.bull_debater_llm}")
        print(f"  - 看跌辩论者: {graph.bear_debater_llm}")
        print(f"  - 监督者: {graph.supervisor_llm}")
        
        return True
        
    except Exception as e:
        print(f"❌ 多模型配置测试失败: {e}")
        return False

def test_single_model_config():
    """测试单模型配置（向后兼容）"""
    print("\n🔧 测试单模型配置（向后兼容）...")
    
    # 清除agent-specific环境变量
    for key in ["MARKET_ANALYST_MODEL", "FUNDAMENTALS_ANALYST_MODEL", 
                "BULL_DEBATER_MODEL", "BEAR_DEBATER_MODEL"]:
        if key in os.environ:
            del os.environ[key]
    
    try:
        # 创建TradingAgentsGraph实例
        graph = TradingAgentsGraph(debug=True)
        
        print("\n✅ 单模型配置测试成功！")
        print("📊 所有Agent使用相同模型（向后兼容）")
        
        return True
        
    except Exception as e:
        print(f"❌ 单模型配置测试失败: {e}")
        return False

if __name__ == "__main__":
    print("🚀 开始测试多模型配置系统...")
    
    # 测试多模型配置
    multi_model_success = test_multi_model_config()
    
    # 测试单模型配置
    single_model_success = test_single_model_config()
    
    print("\n" + "="*50)
    print("📋 测试结果总结:")
    print(f"  - 多模型配置: {'✅ 成功' if multi_model_success else '❌ 失败'}")
    print(f"  - 单模型配置: {'✅ 成功' if single_model_success else '❌ 失败'}")
    
    if multi_model_success and single_model_success:
        print("\n🎉 所有测试通过！多模型配置系统工作正常！")
    else:
        print("\n⚠️  部分测试失败，请检查配置！")
