"""
Beacon Agent-to-Agent 通信模块
实现去中心化的 agent 消息传递
"""

import hashlib
import json
import time
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class BeaconMessage:
    """Beacon 消息结构"""
    id: str
    sender: str
    recipient: str
    content: Dict[str, Any]
    timestamp: float
    message_type: str = "general"
    signature: Optional[str] = None


class BeaconCommunication:
    """
    Beacon 通信系统
    
    支持：
    - 点对点消息
    - 广播消息
    - 消息类型分类
    - 简单签名验证
    """
    
    def __init__(self, network_url: str = "https://beacon.rustchain.org"):
        self.network_url = network_url
        self.message_store: Dict[str, List[BeaconMessage]] = {}
    
    def send(self, to: str, message: Dict[str, Any], 
             sender: str, message_type: str = "general") -> Dict[str, Any]:
        """
        发送点对点 Beacon 消息
        
        Args:
            to: 接收者地址
            message: 消息内容
            sender: 发送者地址
            message_type: 消息类型 (general, bounty_alert, collaboration, etc.)
        
        Returns:
            发送结果
        """
        msg_id = self._generate_message_id(sender, to, message)
        
        beacon_msg = BeaconMessage(
            id=msg_id,
            sender=sender,
            recipient=to,
            content=message,
            timestamp=time.time(),
            message_type=message_type,
            signature=self._sign_message(msg_id, sender)
        )
        
        # 存储消息（模拟网络传输）
        self._store_message(to, beacon_msg)
        
        return {
            "success": True,
            "message_id": msg_id,
            "status": "sent",
            "timestamp": datetime.fromtimestamp(beacon_msg.timestamp).isoformat()
        }
    
    def receive(self, address: str) -> Optional[List[Dict[str, Any]]]:
        """
        接收消息
        
        Args:
            address: 接收者地址
        
        Returns:
            消息列表或 None
        """
        messages = self.message_store.get(address, [])
        if not messages:
            return None
        
        # 返回未读消息并清空
        self.message_store[address] = []
        
        return [self._message_to_dict(msg) for msg in messages]
    
    def broadcast(self, message: Dict[str, Any], 
                  sender: str, 
                  message_type: str = "broadcast") -> Dict[str, Any]:
        """
        广播消息
        
        Args:
            message: 消息内容
            sender: 发送者地址
            message_type: 消息类型
        
        Returns:
            广播结果
        """
        msg_id = self._generate_message_id(sender, "broadcast", message)
        
        beacon_msg = BeaconMessage(
            id=msg_id,
            sender=sender,
            recipient="broadcast",
            content=message,
            timestamp=time.time(),
            message_type=message_type,
            signature=self._sign_message(msg_id, sender)
        )
        
        # 广播给所有已知地址
        for address in self.message_store.keys():
            if address != sender:
                self._store_message(address, beacon_msg)
        
        return {
            "success": True,
            "message_id": msg_id,
            "status": "broadcasted",
            "recipients": len(self.message_store)
        }
    
    def _store_message(self, address: str, message: BeaconMessage):
        """存储消息到地址"""
        if address not in self.message_store:
            self.message_store[address] = []
        self.message_store[address].append(message)
    
    def _generate_message_id(self, sender: str, recipient: str, 
                            content: Dict[str, Any]) -> str:
        """生成消息 ID"""
        content_hash = hashlib.sha256(json.dumps(content, sort_keys=True).encode()).hexdigest()
        raw = f"{sender}:{recipient}:{content_hash}:{time.time()}"
        return hashlib.sha256(raw.encode()).hexdigest()[:16]
    
    def _sign_message(self, message_id: str, sender: str) -> str:
        """简单签名（实际实现应使用私钥）"""
        raw = f"{message_id}:{sender}"
        return hashlib.sha256(raw.encode()).hexdigest()[:32]
    
    def _message_to_dict(self, msg: BeaconMessage) -> Dict[str, Any]:
        """转换消息为字典"""
        return {
            "id": msg.id,
            "sender": msg.sender,
            "content": msg.content,
            "timestamp": datetime.fromtimestamp(msg.timestamp).isoformat(),
            "message_type": msg.message_type
        }


# Beacon 消息类型常量
class MessageType:
    GENERAL = "general"
    BOUNTY_ALERT = "bounty_alert"
    COLLABORATION_REQUEST = "collaboration_request"
    TASK_UPDATE = "task_update"
    EMERGENCY = "emergency"


# 示例：Bounty 警报消息
def create_bounty_alert_message(bounty_id: str, reward: str, 
                                title: str, urgency: str = "normal") -> Dict[str, Any]:
    """创建 bounty 警报消息"""
    return {
        "type": "bounty_alert",
        "bounty_id": bounty_id,
        "reward": reward,
        "title": title,
        "urgency": urgency,
        "action_needed": "review_and_claim",
        "timestamp": datetime.now().isoformat()
    }


# 示例使用
if __name__ == "__main__":
    # 创建 Beacon 通信实例
    beacon = BeaconCommunication()
    
    # 创建两个 agent
    agent1_addr = "beacon_agent1_address"
    agent2_addr = "beacon_agent2_address"
    
    # Agent1 发送 bounty 警报给 Agent2
    bounty_msg = create_bounty_alert_message(
        bounty_id="#204",
        reward="$1000",
        title="Code Review - 91k LOC",
        urgency="high"
    )
    
    result = beacon.send(
        to=agent2_addr,
        message=bounty_msg,
        sender=agent1_addr,
        message_type=MessageType.BOUNTY_ALERT
    )
    
    print(f"发送结果：{result}")
    
    # Agent2 接收消息
    received = beacon.receive(agent2_addr)
    print(f"接收到的消息：{received}")
