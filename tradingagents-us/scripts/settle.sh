#!/usr/bin/env bash
# Settle (score) logged TradingAgents decisions whose holding window has traded. Uses same env as run_us.sh.
set -euo pipefail
cd "$(dirname "$0")/.."
K=$(grep '^MUSE2API_KEY=' /workspace/muse2api/.env | cut -d= -f2-); export OPENAI_COMPATIBLE_API_KEY="$K"; unset K
export TRADINGAGENTS_LLM_PROVIDER=openai_compatible TRADINGAGENTS_LLM_BACKEND_URL=http://127.0.0.1:18610/v1
export TRADINGAGENTS_QUICK_THINK_LLM=muse-spark TRADINGAGENTS_DEEP_THINK_LLM=muse-spark TRADINGAGENTS_NO_UPDATE_CHECK=1
D="$PWD/.run/data"; export TRADINGAGENTS_RESULTS_DIR="$D/logs" TRADINGAGENTS_CACHE_DIR="$D/cache" TRADINGAGENTS_MEMORY_LOG_PATH="$D/memory/trading_memory.md"
exec timeout 1800 .venv/bin/python - <<'PY'
from tradingagents.default_config import DEFAULT_CONFIG
from tradingagents.graph.trading_graph import TradingAgentsGraph
print(TradingAgentsGraph(config=DEFAULT_CONFIG.copy()).settle_all_pending())
PY
