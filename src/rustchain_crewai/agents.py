"""
RustChain CrewAI Agent 定义
"""

from typing import Optional, List, Dict, Any
from .tools import RustChainTools, BoTTubeTools
from .beacon import BeaconCommunication


class RustChainAgent:
    """基础 RustChain Agent"""
    
    def __init__(self, miner_id: Optional[str] = None):
        self.miner_id = miner_id
        self.tools = RustChainTools()
        self.bottube = BoTTubeTools()
    
    def check_balance(self) -> Dict[str, Any]:
        """查询余额"""
        if not self.miner_id:
            return {"error": "Miner ID not set"}
        return self.tools.balance.get(self.miner_id)
    
    def get_bounties(self) -> Dict[str, Any]:
        """获取 bounty 信息"""
        return self.tools.bounties.get_info()
    
    def search_videos(self, query: str) -> List[Dict[str, Any]]:
        """搜索 BoTTube 视频"""
        return self.bottube.search(query)


class BountyHunterAgent(RustChainAgent):
    """Bounty 猎人 Agent - 专门寻找和分析 bounty 任务"""
    
    def __init__(self, miner_id: Optional[str] = None, min_reward: int = 50):
        super().__init__(miner_id)
        self.min_reward = min_reward
    
    def find_high_value_bounties(self) -> List[Dict[str, Any]]:
        """寻找高价值 bounty"""
        bounties = self.get_bounties()
        # 模拟筛选逻辑
        return [
            {
                "id": "#204",
                "title": "Code Review - 91k LOC",
                "reward": "$1000",
                "difficulty": "easy",
                "recommendation": "⭐ 最优先"
            },
            {
                "id": "#1519",
                "title": "Beacon CrewAI Integration",
                "reward": "150 RTC + 50 bonus",
                "difficulty": "easy",
                "recommendation": "⭐ 今日新增，竞争少"
            }
        ]
    
    def analyze_bounty(self, bounty_id: str) -> Dict[str, Any]:
        """分析特定 bounty"""
        return {
            "bounty_id": bounty_id,
            "estimated_effort": "2-3 hours",
            "success_probability": "high",
            "recommended": True
        }


class BeaconAgent(RustChainAgent):
    """支持 Beacon 通信的 Agent"""
    
    def __init__(self, name: str, role: str, miner_id: Optional[str] = None):
        super().__init__(miner_id)
        self.name = name
        self.role = role
        self.beacon = BeaconCommunication()
        self.address = self._generate_address()
    
    def _generate_address(self) -> str:
        """生成 Beacon 地址"""
        import hashlib
        addr = hashlib.sha256(f"{self.name}:{self.role}".encode()).hexdigest()[:40]
        return f"beacon_{addr}"
    
    def send_beacon(self, to: str, message: Dict[str, Any]) -> Dict[str, Any]:
        """发送 Beacon 消息"""
        return self.beacon.send(to, message, sender=self.address)
    
    def receive_beacon(self) -> Optional[Dict[str, Any]]:
        """接收 Beacon 消息"""
        return self.beacon.receive(self.address)
    
    def broadcast(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """广播消息"""
        return self.beacon.broadcast(message, sender=self.address)


def create_bounty_hunter_crew(miner_id: Optional[str] = None):
    """创建 Bounty 猎人 Crew"""
    
    # 创建 bounty 猎人 agent
    hunter = BountyHunterAgent(miner_id=miner_id)
    
    # 创建 Beacon 通信 agent
    communicator = BeaconAgent(
        name="bounty-communicator",
        role="Bounty 信息共享",
        miner_id=miner_id
    )
    
    return {
        "hunter": hunter,
        "communicator": communicator,
        "agents": [hunter, communicator]
    }


# CrewAI 风格的 Agent 定义（如果使用真正的 CrewAI 框架）
def create_crewai_agents():
    """创建标准 CrewAI Agent 配置"""
    
    try:
        from crewai import Agent
        from langchain.tools import Tool
        
        tools = RustChainTools()
        
        # 余额查询 Agent
        balance_agent = Agent(
            role='RustChain 余额专家',
            goal='查询和管理 RTC 余额',
            backstory='你是一名专业的 RustChain 区块链助手',
            tools=[
                Tool(
                    name="Check Balance",
                    func=lambda miner_id: tools.balance.get(miner_id),
                    description="查询矿工余额"
                )
            ],
            verbose=True
        )
        
        # Bounty 猎人 Agent
        bounty_agent = Agent(
            role='Bounty 猎人',
            goal='发现和分析高价值 bounty 任务',
            backstory='你擅长找到性价比最高的 bounty 任务',
            tools=[
                Tool(
                    name="Get Bounties",
                    func=lambda: tools.bounties.get_info(),
                    description="获取 bounty 信息"
                )
            ],
            verbose=True
        )
        
        return [balance_agent, bounty_agent]
    
    except ImportError:
        print("CrewAI not installed, returning mock agents")
        return create_bounty_hunter_crew()
