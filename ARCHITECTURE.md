---
type: ssot
owner: governance-team
last_updated: 2026-12-16
last-reviewed: 2026-12-16
lifecycle: entry
status: active
---

# Swarm Engine — Architecture

> **Layer**: L1 运行时（编排）
> **Role**: 群体智能引擎 —— 拍卖 / 竞价 / DAG / 生命周期 / 经济账本的多智能体任务编排
> **Stack**: Python 3.10+ / uv / pytest

## 模块

| 模块 | 职责 |
|:-----|:-----|
| `auctioneer` / `bidder` | 市场化任务分配（多 Agent 竞价） |
| `dag` | 任务依赖图编排 |
| `lifecycle_manager` | 全生命周期（状态机 / 治理 / 持久化 / 看门狗） |
| `economy_seed` | EnergyLedger 经济账本 / 资源核算 |
| `conflict_resolution` | CRDT 冲突解决（LWW / ORSet / VectorClock） |
| `semantic_orchestrator` | 语义编排 / 意图分类 / 路由 |
| `worker_dispatcher` | Worker 分发 / 执行 / 监控 |
| `event_bus` | 事件总线 / 消息代理 |

## 目录结构

```
omostation-swarm-engine/
├── src/swarm_engine/    # 上述各模块
├── tests/
├── pyproject.toml
└── README.md
```

## 备注

前身为 `engine_core`，从 SharedBrain `D_Execution` 提取。
