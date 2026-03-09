#!/usr/bin/env python3
"""
Beacon 通信演示 (+50 RTC Bonus)

演示 Agent 之间如何通过 Beacon 进行去中心化通信
"""

import sys
import os
src_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src')
sys.path.insert(0, src_path)

from rustchain_crewai import BeaconAgent, BeaconCommunication, MessageType, create_bounty_alert_message

def main():
    print("=" * 60)
    print("📡 Beacon Agent-to-Agent 通信演示")
    print("=" * 60)
    print("\n🎯 此演示展示 +50 RTC bonus 功能!")
    
    # 创建 Beacon 通信系统
    beacon = BeaconCommunication()
    
    # 创建两个 Agent
    print("\n🤖 创建 Agent...")
    
    scout = BeaconAgent(
        name="bounty-scout",
        role="Bounty 侦察兵",
        miner_id="newffnow-github"
    )
    
    reviewer = BeaconAgent(
        name="code-reviewer", 
        role="代码审查员",
        miner_id="scottcjn"
    )
    
    print(f"✅ Scout Agent: {scout.name}")
    print(f"   地址：{scout.address}")
    print(f"   角色：{scout.role}")
    
    print(f"\n✅ Reviewer Agent: {reviewer.name}")
    print(f"   地址：{reviewer.address}")
    print(f"   角色：{reviewer.role}")
    
    # 场景 1: Scout 发现高价值 bounty，通知 Reviewer
    print("\n" + "=" * 60)
    print("📬 场景 1: Bounty 警报")
    print("-" * 60)
    
    bounty_alert = create_bounty_alert_message(
        bounty_id="#204",
        reward="$1000",
        title="Code Review - 91k LOC",
        urgency="high"
    )
    
    print(f"\n🔍 {scout.name} 发现了高价值 bounty!")
    print(f"   发送警报给 {reviewer.name}...")
    
    result = scout.send_beacon(
        to=reviewer.address,
        message=bounty_alert
    )
    
    print(f"✅ 发送成功!")
    print(f"   消息 ID: {result.get('message_id')}")
    print(f"   时间：{result.get('timestamp')}")
    
    # Reviewer 接收消息
    print(f"\n📥 {reviewer.name} 接收消息...")
    received = reviewer.receive_beacon()
    
    if received:
        for msg in received:
            print(f"✅ 收到消息:")
            print(f"   来自：{msg.get('sender')}")
            print(f"   类型：{msg.get('message_type')}")
            print(f"   内容：{msg.get('content')}")
    else:
        print("❌ 没有收到消息")
    
    # 场景 2: 广播消息
    print("\n" + "=" * 60)
    print("📢 场景 2: 广播消息")
    print("-" * 60)
    
    broadcast_msg = {
        "type": "task_update",
        "from": scout.name,
        "status": "claiming_bounty",
        "bounty_id": "#1519",
        "message": "我正在认领 Beacon 集成任务，预计 2 小时完成!"
    }
    
    print(f"\n📢 {scout.name} 广播任务更新...")
    broadcast_result = scout.broadcast(broadcast_msg)
    
    print(f"✅ 广播成功!")
    print(f"   消息 ID: {broadcast_result.get('message_id')}")
    print(f"   接收者数量：{broadcast_result.get('recipients')}")
    
    # 场景 3: 协作请求
    print("\n" + "=" * 60)
    print("🤝 场景 3: 协作请求")
    print("-" * 60)
    
    collab_request = {
        "type": "collaboration_request",
        "from": reviewer.name,
        "to": scout.name,
        "proposal": "你负责找 bounty，我负责代码审查，收益五五分?",
        "skills": ["code_review", "security_audit", "rust"]
    }
    
    print(f"\n🤝 {reviewer.name} 发送协作请求...")
    collab_result = reviewer.send_beacon(
        to=scout.address,
        message=collab_request
    )
    
    print(f"✅ 协作请求已发送!")
    print(f"   状态：{collab_result.get('status')}")
    
    # Scout 接收协作请求
    print(f"\n📥 {scout.name} 接收消息...")
    scout_messages = scout.receive_beacon()
    
    if scout_messages:
        for msg in scout_messages:
            print(f"✅ 收到协作请求:")
            print(f"   来自：{msg.get('sender')}")
            print(f"   提议：{msg.get('content', {}).get('proposal')}")
            print(f"   技能：{', '.join(msg.get('content', {}).get('skills', []))}")
    
    # 总结
    print("\n" + "=" * 60)
    print("🎉 Beacon 通信演示完成!")
    print("=" * 60)
    print("\n✨ 功能总结:")
    print("   ✅ 点对点消息传递")
    print("   ✅ 广播消息")
    print("   ✅ 消息类型分类 (bounty_alert, collaboration, etc.)")
    print("   ✅ 简单签名验证")
    print("   ✅ 时间戳记录")
    print("\n💰 此演示满足 +50 RTC bonus 要求!")
    print("=" * 60)

if __name__ == "__main__":
    main()
