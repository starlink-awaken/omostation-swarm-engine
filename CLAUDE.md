---
type: ssot
owner: governance-team
last_updated: 2026-12-16
last-reviewed: 2026-12-16
lifecycle: entry
status: active
---

# CLAUDE.md — Swarm Engine

> 群体智能引擎 —— 拍卖 / 竞价 / DAG / 生命周期的多智能体任务编排

## Context

- Stack: Python / uv / pytest
- Responsibility: 群体智能引擎 —— 拍卖 / 竞价 / DAG / 生命周期的多智能体任务编排

## Commands

```bash
uv run pytest tests/ -q
uv run python -m swarm_engine --help
```

## Key Files

```
src/swarm_engine/
tests/
pyproject.toml
```

## Always Do

- 改动前读相关源码与测试；跑项目本地测试。
- 保持文档 frontmatter 的 `last_updated` 与实际一致。

## Never Do

- 不提交密钥/个人身份/绝对本机路径。
- 不绕过 git hooks。

## Resources

- [README.md](README.md) · [AGENTS.md](AGENTS.md) · [ARCHITECTURE.md](ARCHITECTURE.md)
