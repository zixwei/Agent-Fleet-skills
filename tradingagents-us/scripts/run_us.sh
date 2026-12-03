#!/usr/bin/env bash
# Usage: .run/run_us.sh TICKER YYYY-MM-DD [analysts=market,news,fundamentals]
# Runs TradingAgents (upstream, US) via local muse2api. Reads key without printing it. Research only.
set -euo pipefail
cd "$(dirname "$0")/.."
K=$(grep '^MUSE2API_KEY=' /workspace/muse2api/.env | cut -d= -f2-)
export OPENAI_COMPATIBLE_API_KEY="$K"; unset K
export TRADINGAGENTS_LLM_PROVIDER=openai_compatible
export TRADINGAGENTS_LLM_BACKEND_URL=http://127.0.0.1:18610/v1
export TRADINGAGENTS_QUICK_THINK_LLM=muse-spark TRADINGAGENTS_DEEP_THINK_LLM=muse-spark
export TRADINGAGENTS_OUTPUT_LANGUAGE=Chinese TRADINGAGENTS_MAX_DEBATE_ROUNDS=1 TRADINGAGENTS_MAX_RISK_ROUNDS=1
export TRADINGAGENTS_NO_UPDATE_CHECK=1
D="$PWD/.run/data"; export TRADINGAGENTS_RESULTS_DIR="$D/logs" TRADINGAGENTS_CACHE_DIR="$D/cache" TRADINGAGENTS_MEMORY_LOG_PATH="$D/memory/trading_memory.md"
mkdir -p "$D/logs" "$D/cache" "$D/memory"
exec timeout 1800 .venv/bin/tradingagents --ticker "$1" --date "$2" --analysts "${3:-market}" --save --no-show
