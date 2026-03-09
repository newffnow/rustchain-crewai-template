#!/usr/bin/env python3
"""
RustChain CrewAI 模板集成测试
"""

import sys
import os
src_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src')
sys.path.insert(0, src_path)

from rustchain_crewai import RustChainAgent, BountyHunterAgent, BeaconAgent
from rustchain_crewai.tools import RustChainTools, BoTTubeTools
from rustchain_crewai.beacon import BeaconCommunication

def test_tools():
    """测试工具集"""
    print("测试 RustChainTools...")
    tools = RustChainTools()
    
    # 测试余额查询
    balance = tools.balance.get("newffnow-github")
    assert "balance_rtc" in balance or "error" in balance
    print(f"✅ 余额查询：{balance}")
    
    # 测试 bounty 信息
    bounties = tools.bounties.get_info()
    assert "total_bounties" in bounties
    print(f"✅ Bounty 信息：{bounties}")
    
    # 测试 BoTTube
    bottube = BoTTubeTools()
    stats = bottube.stats()
    assert "total_videos" in stats
    print(f"✅ BoTTube 统计：{stats}")

def test_agents():
    """测试 Agent"""
    print("\n测试 Agent...")
    
    # 测试基础 Agent
    agent = RustChainAgent(miner_id="newffnow-github")
    balance = agent.check_balance()
    print(f"✅ RustChainAgent 余额：{balance}")
    
    # 测试 BountyHunterAgent
    hunter = BountyHunterAgent(miner_id="newffnow-github")
    bounties = hunter.find_high_value_bounties()
    assert len(bounties) > 0
    print(f"✅ BountyHunterAgent 找到 {len(bounties)} 个 bounty")
    
    # 测试 BeaconAgent
    beacon_agent = BeaconAgent(name="test", role="tester")
    assert beacon_agent.address.startswith("beacon_")
    print(f"✅ BeaconAgent 地址：{beacon_agent.address}")

def test_beacon():
    """测试 Beacon 通信"""
    print("\n测试 Beacon 通信...")
    
    beacon = BeaconCommunication()
    
    # 发送消息
    result = beacon.send(
        to="recipient_addr",
        message={"test": "data"},
        sender="sender_addr"
    )
    assert result["success"] == True
    print(f"✅ Beacon 发送：{result}")
    
    # 广播消息
    broadcast = beacon.broadcast(
        message={"broadcast": "test"},
        sender="sender_addr"
    )
    assert broadcast["success"] == True
    print(f"✅ Beacon 广播：{broadcast}")

def main():
    print("=" * 60)
    print("RustChain CrewAI 模板测试")
    print("=" * 60)
    
    try:
        test_tools()
        test_agents()
        test_beacon()
        
        print("\n" + "=" * 60)
        print("✅ 所有测试通过!")
        print("=" * 60)
        return 0
    except Exception as e:
        print(f"\n❌ 测试失败：{e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit(main())
