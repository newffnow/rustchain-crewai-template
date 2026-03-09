#!/usr/bin/env python3
"""
Bounty 猎人示例

演示如何使用 BountyHunterAgent 发现和分析高价值 bounty 任务
"""

import sys
import os
src_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src')
sys.path.insert(0, src_path)

from rustchain_crewai import BountyHunterAgent, create_bounty_hunter_crew

def main():
    print("=" * 60)
    print("🎯 RustChain Bounty 猎人示例")
    print("=" * 60)
    
    # 创建 Bounty 猎人 Agent
    hunter = BountyHunterAgent(
        miner_id="newffnow-github",
        min_reward=50  # 只关注 50+ RTC 的任务
    )
    
    # 查询自己的余额
    print("\n💰 当前余额...")
    balance = hunter.check_balance()
    if "error" not in balance:
        print(f"   {balance.get('balance_rtc')} RTC (~${balance.get('balance_rtc', 0) * 0.10:.2f})")
    
    # 寻找高价值 bounty
    print("\n🔍 寻找高价值 bounty...")
    print("-" * 60)
    
    bounties = hunter.find_high_value_bounties()
    
    for i, bounty in enumerate(bounties, 1):
        print(f"\n{i}. {bounty.get('title')}")
        print(f"   ID: {bounty.get('id')}")
        print(f"   奖金：{bounty.get('reward')}")
        print(f"   难度：{bounty.get('difficulty')}")
        print(f"   推荐：{bounty.get('recommendation')}")
    
    # 分析特定 bounty
    print("\n" + "=" * 60)
    print("📊 详细分析 #204 (Code Review)...")
    print("-" * 60)
    
    analysis = hunter.analyze_bounty("#204")
    print(f"预计工作量：{analysis.get('estimated_effort')}")
    print(f"成功概率：{analysis.get('success_probability')}")
    print(f"推荐指数：{'⭐⭐⭐⭐⭐' if analysis.get('recommended') else '⭐⭐⭐'}")
    
    # 创建完整 crew
    print("\n" + "=" * 60)
    print("👥 创建 Bounty 猎人 Crew...")
    print("-" * 60)
    
    crew = create_bounty_hunter_crew(miner_id="newffnow-github")
    print(f"✅ 创建成功！包含 {len(crew['agents'])} 个 Agent")
    print(f"   - BountyHunterAgent (miner_id: {crew['hunter'].miner_id})")
    print(f"   - {crew['communicator'].name} (Beacon 地址：{crew['communicator'].address})")
    
    print("\n" + "=" * 60)
    print("🎉 示例完成！准备开始赚钱！💰")
    print("=" * 60)

if __name__ == "__main__":
    main()
