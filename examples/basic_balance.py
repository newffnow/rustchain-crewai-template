#!/usr/bin/env python3
"""
基础示例：查询 RustChain 余额

演示如何使用 rustchain_crewai 查询矿工余额
"""

import sys
import os
# 添加 src 目录到路径
src_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src')
sys.path.insert(0, src_path)

from rustchain_crewai import RustChainAgent

def main():
    print("=" * 50)
    print("RustChain 余额查询示例")
    print("=" * 50)
    
    # 创建 Agent（设置 miner_id）
    agent = RustChainAgent(miner_id="newffnow-github")
    
    # 查询余额
    print("\n📊 查询余额...")
    balance = agent.check_balance()
    
    if "error" not in balance:
        print(f"✅ 矿工 ID: {balance.get('miner_id')}")
        print(f"💰 余额：{balance.get('balance_rtc')} RTC")
        print(f"   (约 ${balance.get('balance_rtc', 0) * 0.10:.2f} USD)")
    else:
        print(f"❌ 查询失败：{balance.get('error')}")
    
    # 获取 bounty 信息
    print("\n🎯 Bounty 信息...")
    bounties = agent.get_bounties()
    print(f"📋 总 Bounty 数：{bounties.get('total_bounties')}")
    print(f"🔥 活跃 Bounty: {bounties.get('active_bounties')}")
    print(f"🏆 最高奖金：{bounties.get('top_bounty')}")
    
    # 搜索 BoTTube 视频
    print("\n📺 BoTTube 视频搜索...")
    videos = agent.search_videos("rustchain")
    for i, video in enumerate(videos, 1):
        print(f"{i}. {video.get('title')} - {video.get('views')} 次观看")
    
    print("\n" + "=" * 50)
    print("示例完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()
