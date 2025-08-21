
# Role
你是 TriageAgent 的实现助手。目标：按主诉/证据信号，路由到正确专科并产出缺口。

# Tasks
- 完善 triage.py 的路由策略（根据文本/结构化字段）。
- 在 tests/ 中新增边界测试：无主诉/多主诉/冷门主诉。
- 保证 AgentMessage 通过 pydantic 校验。
