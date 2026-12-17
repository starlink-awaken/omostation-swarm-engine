#!/usr/bin/env bash
# Swarm Engine 自检演示。
# 运行：cd omostation-swarm-engine && uv run bash examples/swarm_engine_demo.sh
set -euo pipefail
uv run python -c "import swarm_engine; from swarm_engine import dag, router; print('swarm_engine / dag / router OK')"
uv run pytest tests/ -q 2>&1 | tail -5
