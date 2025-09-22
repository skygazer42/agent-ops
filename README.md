# Agent Ops Playbook

一个用于**Agent-Ops 实战**的可执行仓库：可观测性/评测/稳定性/成本延迟/工具治理/安全与多智能体编排。内置：最小可用 ReAct Agent、工具注册（calculator/local_search）、JSONL 日志、评测脚本、FastAPI 服务。

## 快速开始
```bash
pip install -r requirements.txt && cp .env.example .env
./scripts/run_api.sh
python -m orchestrators.single_loop_cli --task "计算 12*7+5"
python -m eval.simulate_tasks  # 跑示例任务集
```

MIT © 2025 Agent Ops
