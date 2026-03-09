"""
RustChain CrewAI Template
集成 RustChain 区块链工具和 Beacon 通信的 CrewAI 框架
"""

from .agents import (
    RustChainAgent,
    BountyHunterAgent,
    BeaconAgent,
    create_bounty_hunter_crew,
)
from .tools import RustChainTools, BoTTubeTools
from .beacon import BeaconCommunication, MessageType, create_bounty_alert_message

__version__ = "1.0.0"
__author__ = "newffnow"

__all__ = [
    "RustChainAgent",
    "BountyHunterAgent",
    "BeaconAgent",
    "create_bounty_hunter_crew",
    "RustChainTools",
    "BoTTubeTools",
    "BeaconCommunication",
]
