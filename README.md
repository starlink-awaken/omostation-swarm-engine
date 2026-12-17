---
title: README
type: doc
status: active
last-reviewed: 2026-12-16
---

# Swarm Engine

🌐 [简体中文](README.zh.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Contributing](https://img.shields.io/badge/TRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Security](https://img.shields.io/badge/security-policy-blue.svg)](SECURITY.md)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![uv](https://img.shields.io/badge/uv-package%20manager-purple.svg)](https://docs.astral.sh/uv/)

> L1 · 群体智能引擎 —— 拍卖 / 竞价 / DAG / 生命周期 / 经济账本的多智能体任务编排框架。


> 📖 **上手**：[`docs/GUIDE.md`](docs/GUIDE.md) · ▶️ **可运行示例**：[`examples/`](examples/)

## What It Owns

多智能体任务编排：市场化任务分配（auctioneer/bidder）、依赖图编排（DAG）、全生命周期管理、经济账本（EnergyLedger）、CRDT 冲突解决、语义编排、Worker 分发与事件总线。

## Installation

```bash
uv sync
```

Requires Python 3.10+（见 `pyproject.toml`）。

## Quick Start

```bash
uv run pytest tests/ -q
```

## Key Surfaces

- `src/swarm_engine/`
  - `auctioneer` / `bidder` —— 竞价任务分配
  - `dag` —— 依赖图编排
  - `lifecycle_manager` —— 生命周期（状态机 / 持久化 / 看门狗）
  - `economy_seed` —— EnergyLedger 经济账本
  - `conflict_resolution` —— CRDT（LWW / ORSet / VectorClock）
  - `semantic_orchestrator` —— 语义编排 / 路由
  - `worker_dispatcher`、`event_bus`
- `tests/`
- `pyproject.toml`

## Documentation

- Developer guide: [`AGENTS.md`](AGENTS.md) · AI context: [`CLAUDE.md`](CLAUDE.md) · [ARCHITECTURE.md](ARCHITECTURE.md)

## SSOT Rules

运行态事实、计数、端口与健康读数不在此维护，以源码与 workspace registry 为准。

## Project Governance

- [Contributing](CONTRIBUTING.md) · [Security Policy](SECURITY.md) · [Changelog](CHANGELOG.md)
- [License](LICENSE) · [Code of Conduct](CODE_OF_CONDUCT.md)

## Getting Help

- [Architecture Overview](ARCHITECTURE.md) · [AGENTS.md](AGENTS.md)

---

## 项目状态 (动态数据)

| 指标 | 权威读源 | 说明 |
|------|----------|------|
| 版本 | `pyproject.toml` → `[project.version]` | 以 pyproject.toml 为准 |
| 源文件数 | `find src -name "*.py" \| wc -l` | 以实际文件为准 |
| 测试文件数 | `find tests -name "*.py" \| wc -l` | 以实际文件为准 |
