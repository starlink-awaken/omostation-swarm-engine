# Swarm Engine 引导与使用手册

> 群体智能引擎：拍卖 / 竞价 / DAG / 生命周期的多智能体任务编排。

## 这是什么

Swarm Engine 把多智能体协作抽象成**任务编排**：竞价/拍卖分配、DAG 依赖、生命周期管理，
供上层（编排器、Agent 框架）调用。

## 安装

```bash
uv sync
```

## 快速开始

```bash
uv run python -c "import swarm_engine; print('swarm_engine OK')"
uv run pytest tests/ -q
```

## 命令参考

该仓以**库**形式被依赖（无独立 CLI）。上层入口见 `metaos` / `runtime`。

| 模块 | 职责 |
|---|---|
| `swarm_engine.dag` | 任务 DAG |
| `swarm_engine.router` | 路由 |
| `swarm_engine` 其余模块 | 竞价/拍卖/生命周期 |

## 示例

- [`../examples/swarm_engine_demo.sh`](../examples/swarm_engine_demo.sh)

## 延伸阅读

- [README.md](../README.md) · [ARCHITECTURE.md](../ARCHITECTURE.md)
