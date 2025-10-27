#!/usr/bin/env python3
"""
解析和显示各个agent的详细分析内容
"""

import json
import sys
from pathlib import Path

def parse_agent_analysis(analysis_file: str):
    """解析agent分析内容"""
    
    try:
        with open(analysis_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"❌ 无法读取文件 {analysis_file}: {e}")
        return None
    
    print("=" * 80)
    print(f"📊 {data.get('ticker', 'N/A')} - {data.get('date', 'N/A')} 分析结果")
    print("=" * 80)
    
    # 1. Market Analyst (技术分析)
    print("\n🔍 1. MARKET ANALYST (技术分析)")
    print("-" * 50)
    if 'market_analysis' in data:
        try:
            market_data = json.loads(data['market_analysis'])
            print(f"分析摘要: {market_data.get('analysis_summary', 'N/A')}")
            print(f"市场情绪: {market_data.get('market_sentiment', 'N/A')}")
            print(f"置信度: {market_data.get('confidence_score', 0):.1%}")
            
            # 趋势分析
            trend = market_data.get('trend_analysis', {})
            print(f"\n趋势分析:")
            print(f"  短期: {trend.get('short_term', 'N/A')}")
            print(f"  中期: {trend.get('medium_term', 'N/A')}")
            print(f"  长期: {trend.get('long_term', 'N/A')}")
            
            # 关键指标
            indicators = market_data.get('selected_indicators', [])
            if indicators:
                print(f"\n技术指标:")
                for indicator in indicators:
                    print(f"  - {indicator.get('name', 'N/A')}: {indicator.get('value', 'N/A')} ({indicator.get('signal', 'N/A')})")
            
            # 关键洞察
            insights = market_data.get('key_insights', [])
            if insights:
                print(f"\n关键洞察:")
                for insight in insights:
                    print(f"  - {insight}")
            
            # 风险因素
            risks = market_data.get('risk_factors', [])
            if risks:
                print(f"\n风险因素:")
                for risk in risks:
                    print(f"  - {risk}")
                    
        except json.JSONDecodeError:
            print("❌ 无法解析市场分析数据")
            print(f"原始数据: {data['market_analysis'][:200]}...")
    else:
        print("❌ 缺少市场分析数据")
    
    # 2. Fundamental Analyst (基本面分析)
    print("\n\n📈 2. FUNDAMENTAL ANALYST (基本面分析)")
    print("-" * 50)
    if 'fundamental_analysis' in data:
        try:
            fundamental_data = json.loads(data['fundamental_analysis'])
            print(f"分析摘要: {fundamental_data.get('analysis_summary', 'N/A')}")
            print(f"基本面评级: {fundamental_data.get('fundamental_rating', 'N/A')}")
            print(f"置信度: {fundamental_data.get('confidence_score', 0):.1%}")
            
            # 估值分析
            valuation = fundamental_data.get('valuation', {})
            print(f"\n估值分析:")
            print(f"  PE比率: {valuation.get('pe_ratio', 'N/A')}")
            print(f"  PEG比率: {valuation.get('peg_ratio', 'N/A')}")
            print(f"  市净率: {valuation.get('price_to_book', 'N/A')}")
            print(f"  估值结论: {valuation.get('valuation_verdict', 'N/A')}")
            
            # 财务健康
            health = fundamental_data.get('financial_health', {})
            print(f"\n财务健康:")
            print(f"  流动性评分: {health.get('liquidity_score', 'N/A')}/10")
            print(f"  杠杆评分: {health.get('leverage_score', 'N/A')}/10")
            print(f"  盈利能力评分: {health.get('profitability_score', 'N/A')}/10")
            print(f"  现金流评分: {health.get('cash_flow_score', 'N/A')}/10")
            print(f"  整体健康: {health.get('overall_health', 'N/A')}")
            
            # 增长分析
            growth = fundamental_data.get('growth', {})
            print(f"\n增长分析:")
            print(f"  收入增长趋势: {growth.get('revenue_growth_trend', 'N/A')}")
            print(f"  盈利增长趋势: {growth.get('earnings_growth_trend', 'N/A')}")
            print(f"  增长可持续性: {growth.get('growth_sustainability', 'N/A')}")
            
            # 关键优势
            strengths = fundamental_data.get('key_strengths', [])
            if strengths:
                print(f"\n关键优势:")
                for strength in strengths:
                    print(f"  - {strength}")
            
            # 风险信号
            red_flags = fundamental_data.get('red_flags', [])
            if red_flags:
                print(f"\n风险信号:")
                for flag in red_flags:
                    print(f"  - {flag}")
                    
        except json.JSONDecodeError:
            print("❌ 无法解析基本面分析数据")
            print(f"原始数据: {data['fundamental_analysis'][:200]}...")
    else:
        print("❌ 缺少基本面分析数据")
    
    # 3. Bull Debater (看涨辩论)
    print("\n\n🐂 3. BULL DEBATER (看涨辩论)")
    print("-" * 50)
    if 'bull_argument' in data:
        try:
            bull_data = json.loads(data['bull_argument'])
            print(f"看涨论点: {bull_data.get('thesis_summary', 'N/A')}")
            print(f"推荐行动: {bull_data.get('recommended_action', 'N/A')}")
            print(f"信念评分: {bull_data.get('conviction_score', 0):.1%}")
            print(f"目标方向: {bull_data.get('target_price_direction', 'N/A')}")
            print(f"时间范围: {bull_data.get('time_horizon', 'N/A')}")
            
            # 看涨信号
            signals = bull_data.get('bullish_signals', {})
            tech_signals = signals.get('technical_signals', [])
            fund_signals = signals.get('fundamental_signals', [])
            
            if tech_signals:
                print(f"\n技术看涨信号:")
                for signal in tech_signals:
                    print(f"  - {signal}")
            
            if fund_signals:
                print(f"\n基本面看涨信号:")
                for signal in fund_signals:
                    print(f"  - {signal}")
            
            # 催化剂
            catalysts = bull_data.get('catalysts', {})
            near_term = catalysts.get('near_term', [])
            long_term = catalysts.get('long_term', [])
            
            if near_term:
                print(f"\n短期催化剂:")
                for catalyst in near_term:
                    print(f"  - {catalyst}")
            
            if long_term:
                print(f"\n长期催化剂:")
                for catalyst in long_term:
                    print(f"  - {catalyst}")
                    
        except json.JSONDecodeError:
            print("❌ 无法解析看涨辩论数据")
            print(f"原始数据: {data['bull_argument'][:200]}...")
    else:
        print("❌ 缺少看涨辩论数据")
    
    # 4. Bear Debater (看跌辩论)
    print("\n\n🐻 4. BEAR DEBATER (看跌辩论)")
    print("-" * 50)
    if 'bear_argument' in data:
        try:
            bear_data = json.loads(data['bear_argument'])
            print(f"看跌论点: {bear_data.get('thesis_summary', 'N/A')}")
            print(f"推荐行动: {bear_data.get('recommended_action', 'N/A')}")
            print(f"信念评分: {bear_data.get('conviction_score', 0):.1%}")
            print(f"目标方向: {bear_data.get('target_price_direction', 'N/A')}")
            print(f"时间范围: {bear_data.get('time_horizon', 'N/A')}")
            
            # 看跌信号
            signals = bear_data.get('bearish_signals', {})
            tech_signals = signals.get('technical_signals', [])
            fund_signals = signals.get('fundamental_signals', [])
            
            if tech_signals:
                print(f"\n技术看跌信号:")
                for signal in tech_signals:
                    print(f"  - {signal}")
            
            if fund_signals:
                print(f"\n基本面看跌信号:")
                for signal in fund_signals:
                    print(f"  - {signal}")
            
            # 下行风险
            risks = bear_data.get('downside_risks', {})
            near_term = risks.get('near_term', [])
            long_term = risks.get('long_term', [])
            
            if near_term:
                print(f"\n短期下行风险:")
                for risk in near_term:
                    print(f"  - {risk}")
            
            if long_term:
                print(f"\n长期下行风险:")
                for risk in long_term:
                    print(f"  - {risk}")
                    
        except json.JSONDecodeError:
            print("❌ 无法解析看跌辩论数据")
            print(f"原始数据: {data['bear_argument'][:200]}...")
    else:
        print("❌ 缺少看跌辩论数据")
    
    # 5. Supervisor (监督者决策)
    print("\n\n🎯 5. SUPERVISOR (监督者决策)")
    print("-" * 50)
    if 'supervisor_decision' in data:
        try:
            supervisor_data = json.loads(data['supervisor_decision'])
            print(f"执行摘要: {supervisor_data.get('executive_summary', 'N/A')}")
            print(f"市场观点: {supervisor_data.get('market_thesis', 'N/A')}")
            print(f"基本面观点: {supervisor_data.get('fundamental_thesis', 'N/A')}")
            print(f"看涨强度: {supervisor_data.get('bull_case_strength', 'N/A')}/10")
            print(f"看跌强度: {supervisor_data.get('bear_case_strength', 'N/A')}/10")
            print(f"共识方向: {supervisor_data.get('consensus_direction', 'N/A')}")
            print(f"最终置信度: {supervisor_data.get('final_confidence', 0):.1%}")
            
            # 风险分层建议
            print(f"\n风险分层建议:")
            
            low_risk = supervisor_data.get('low_risk_recommendation', {})
            print(f"\n🛡️ 低风险投资者:")
            print(f"  行动: {low_risk.get('action', 'N/A')}")
            print(f"  仓位: {low_risk.get('position_size', 'N/A')}")
            print(f"  策略: {low_risk.get('entry_strategy', 'N/A')}")
            print(f"  理由: {low_risk.get('rationale', 'N/A')}")
            
            medium_risk = supervisor_data.get('medium_risk_recommendation', {})
            print(f"\n⚖️ 中等风险投资者:")
            print(f"  行动: {medium_risk.get('action', 'N/A')}")
            print(f"  仓位: {medium_risk.get('position_size', 'N/A')}")
            print(f"  策略: {medium_risk.get('entry_strategy', 'N/A')}")
            print(f"  理由: {medium_risk.get('rationale', 'N/A')}")
            
            high_risk = supervisor_data.get('high_risk_recommendation', {})
            print(f"\n🚀 高风险投资者:")
            print(f"  行动: {high_risk.get('action', 'N/A')}")
            print(f"  仓位: {high_risk.get('position_size', 'N/A')}")
            print(f"  策略: {high_risk.get('entry_strategy', 'N/A')}")
            print(f"  理由: {high_risk.get('rationale', 'N/A')}")
            
            # 时间展望
            outlook = supervisor_data.get('time_horizon_outlook', {})
            print(f"\n时间展望:")
            print(f"  短期: {outlook.get('short_term', 'N/A')}")
            print(f"  中期: {outlook.get('medium_term', 'N/A')}")
            print(f"  长期: {outlook.get('long_term', 'N/A')}")
            
            # 关键决策因素
            factors = supervisor_data.get('key_decision_factors', [])
            if factors:
                print(f"\n关键决策因素:")
                for factor in factors:
                    print(f"  - {factor}")
            
            # 监控要点
            monitoring = supervisor_data.get('monitoring_points', [])
            if monitoring:
                print(f"\n监控要点:")
                for point in monitoring:
                    print(f"  - {point}")
                    
        except json.JSONDecodeError:
            print("❌ 无法解析监督者决策数据")
            print(f"原始数据: {data['supervisor_decision'][:200]}...")
    else:
        print("❌ 缺少监督者决策数据")
    
    # 最终决策
    print("\n\n🏁 最终决策")
    print("-" * 50)
    print(f"决策: {data.get('decision', 'N/A').upper()}")
    print(f"置信度: {data.get('confidence', 0):.1%}")
    print(f"理由: {data.get('rationale', 'N/A')}")

def main():
    """主函数"""
    
    if len(sys.argv) != 2:
        print("使用方法: python analyze_agents.py <analysis_file.json>")
        print("示例: python analyze_agents.py analysis_TSLA_2024-06-15.json")
        return
    
    analysis_file = sys.argv[1]
    
    if not Path(analysis_file).exists():
        print(f"❌ 文件不存在: {analysis_file}")
        return
    
    parse_agent_analysis(analysis_file)

if __name__ == "__main__":
    main()

