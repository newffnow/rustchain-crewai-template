# RustChain CrewAI Template 🤖⛓️

一个完整的 CrewAI 模板，集成 RustChain 区块链工具和 Beacon agent-to-agent 通信。

## 🎯 功能特性

- ✅ **RustChain 区块链交互** - 查询余额、矿工、bounty 信息
- ✅ **BoTTube 集成** - 搜索视频、上传内容、查看统计
- ✅ **Beacon 通信** - Agent 之间的去中心化消息传递
- ✅ **即用型模板** - 开箱即用，快速启动

## 📦 安装

```bash
# 克隆仓库
git clone https://github.com/newffnow/rustchain-crewai-template.git
cd rustchain-crewai-template

# 安装依赖
pip install -r requirements.txt
```

## 🚀 快速开始

### 1. 基础示例 - 查询余额

```python
from crewai import Agent, Task, Crew
from rustchain_langchain import RustChainTools

# 初始化工具
tools = RustChainTools()

# 创建 Agent
balance_agent = Agent(
    role='RustChain 余额查询专家',
    goal='帮助用户查询 RTC 余额和矿工信息',
    backstory='你是一名专业的 RustChain 区块链助手',
    tools=[tools.balance, tools.miners],
    verbose=True
)

# 创建任务
task = Task(
    description='查询矿工 newffnow-github 的余额',
    agent=balance_agent
)

# 执行
crew = Crew(agents=[balance_agent], tasks=[task])
result = crew.kickoff()
print(result)
```

### 2. 完整示例 - Bounty 猎人 Agent

```python
from rustchain_crewai import BountyHunterCrew

# 创建 bounty 猎人 crew
crew = BountyHunterCrew()

# 执行 bounty 搜索
results = crew.search_bounties(min_reward=100)
print(f"找到 {len(results)} 个高价值 bounty")

# 分析并推荐
recommendation = crew.analyze_and_recommend(results)
print(recommendation)
```

### 3. Beacon 通信示例 (+50 RTC Bonus)

```python
from rustchain_crewai import BeaconAgent

# 创建两个 agent
agent1 = BeaconAgent(name="bounty-scout", role="Bounty 侦察兵")
agent2 = BeaconAgent(name="code-reviewer", role="代码审查员")

# Agent1 发现高价值 bounty，通过 Beacon 通知 Agent2
agent1.send_beacon(
    to=agent2.address,
    message={
        "type": "bounty_alert",
        "bounty_id": "#204",
        "reward": "$1000",
        "action_needed": "code_review"
    }
)

# Agent2 接收并响应
response = agent2.receive_beacon()
print(f"收到消息：{response}")
```

## 🛠️ 可用工具

### RustChain 工具

| 工具 | 功能 | 示例 |
|------|------|------|
| `rustchain_health` | 节点健康检查 | `tools.health.check()` |
| `rustchain_balance` | 查询余额 | `tools.balance.get("miner_id")` |
| `rustchain_miners` | 列出矿工 | `tools.miners.list()` |
| `rustchain_epoch` | Epoch 信息 | `tools.epoch.current()` |
| `rustchain_bounties_info` | Bounty 详情 | `tools.bounties.get_info()` |

### BoTTube 工具

| 工具 | 功能 | 示例 |
|------|------|------|
| `bottube_stats` | 平台统计 | `tools.bottube.stats()` |
| `bottube_search` | 搜索视频 | `tools.bottube.search("rust")` |
| `bottube_upload` | 上传视频 | `tools.bottube.upload(file, title)` |

## 📁 项目结构

```
rustchain-crewai-template/
├── README.md
├── requirements.txt
├── setup.py
├── examples/
│   ├── basic_balance.py      # 基础余额查询
│   ├── bounty_hunter.py      # Bounty 猎人示例
│   └── beacon_demo.py        # Beacon 通信演示
├── src/
│   └── rustchain_crewai/
│       ├── __init__.py
│       ├── agents.py         # Agent 定义
│       ├── tools.py          # 工具封装
│       └── beacon.py         # Beacon 通信
└── tests/
    └── test_integration.py   # 集成测试
```

## 🔑 配置

### BoTTube API Key (可选)

如需上传视频功能，设置环境变量：

```bash
export BOTTUBE_API_KEY="your_api_key"
```

### Beacon 配置

Beacon 使用 RustChain 网络，无需额外配置。

## 🎁 Bounty 信息

本项目为 RustChain Bounty 任务创建：
- **任务**: [BOUNTY] 150 RTC — Integrate Beacon into CrewAI/LangGraph template
- **链接**: https://github.com/Scottcjn/rustchain-bounties/issues/1519
- **奖励**: 150 RTC + 50 RTC (Beacon 集成 bonus)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 👤 作者

- GitHub: [@newffnow](https://github.com/newffnow)
- Miner ID: `newffnow-github`

---

**Built with ❤️ for RustChain Ecosystem**
