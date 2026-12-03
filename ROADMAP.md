# 学习路线图

先完成基础能力，再选择设计模式、应用、基础设施和研究方向。开始前按[本地开发说明](README.md#本地开发)验证目录和 Python 骨架。50 项实验目前处于 `planned`，初始化骨架后仍为 `planned`。推进实验时根据[状态定义](docs/experiment-guide.md#实验状态)同步更新路线图、目录和实验 README。

## 基础能力
- [ ] [01.01 llm-api](01-foundations/01-llm-api/)：模型适配与错误处理
- [ ] [01.02 tool-calling](01-foundations/02-tool-calling/)：工具注册、参数校验和调用分发
- [ ] [01.03 react-agent](01-foundations/03-react-agent/)：观察与行动循环
- [ ] [01.04 agent-loop](01-foundations/04-agent-loop/)：停止条件、步数和预算
- [ ] [01.05 structured-output](01-foundations/05-structured-output/)：Schema 校验及有限重试
- [ ] [01.06 streaming](01-foundations/06-streaming/)：增量解析和取消
- [ ] [01.07 context-engineering](01-foundations/07-context-engineering/)：上下文选择、裁剪和压缩
- [ ] [01.08 agent-memory](01-foundations/08-agent-memory/)：记忆检索与更新

## 设计模式
- [ ] [02.01 prompt-chaining](02-agent-patterns/01-prompt-chaining/)：分步生成和中间结果校验
- [ ] [02.02 routing](02-agent-patterns/02-routing/)：任务分类和回退
- [ ] [02.03 parallelization](02-agent-patterns/03-parallelization/)：并发限制与部分失败
- [ ] [02.04 plan-and-execute](02-agent-patterns/04-plan-and-execute/)：规划、执行与重新规划
- [ ] [02.05 reflection](02-agent-patterns/05-reflection/)：结果检查和有限修订
- [ ] [02.06 evaluator-optimizer](02-agent-patterns/06-evaluator-optimizer/)：评价与迭代优化
- [ ] [02.07 multi-agent](02-agent-patterns/07-multi-agent/)：角色协作与通信
- [ ] [02.08 orchestrator-worker](02-agent-patterns/08-orchestrator-worker/)：动态分解与汇总
- [ ] [02.09 human-in-the-loop](02-agent-patterns/09-human-in-the-loop/)：审批、拒绝和恢复

## 应用实践
- [ ] [03.01 coding-agent](03-agent-applications/01-coding-agent/)：代码检索、修改与测试
- [ ] [03.02 browser-agent](03-agent-applications/02-browser-agent/)：浏览器状态识别和操作
- [ ] [03.03 deep-research-agent](03-agent-applications/03-deep-research-agent/)：搜索、证据和引用核验
- [ ] [03.04 data-analysis-agent](03-agent-applications/04-data-analysis-agent/)：受限代码执行和统计验证
- [ ] [03.05 agentic-rag](03-agent-applications/05-agentic-rag/)：自主检索与证据检查
- [ ] [03.06 text-to-sql-agent](03-agent-applications/06-text-to-sql-agent/)：只读 SQL 生成和校验
- [ ] [03.07 computer-use-agent](03-agent-applications/07-computer-use-agent/)：隔离桌面的视觉操作
- [ ] [03.08 knowledge-base-agent](03-agent-applications/08-knowledge-base-agent/)：索引、更新和引用问答
- [ ] [03.09 devops-agent](03-agent-applications/09-devops-agent/)：模拟故障诊断与审批
- [ ] [03.10 voice-agent](03-agent-applications/10-voice-agent/)：语音交互、延迟和打断

## 基础设施
- [ ] [04.01 agent-runtime](04-agent-infrastructure/01-agent-runtime/)：持久化状态、恢复和幂等
- [ ] [04.02 agent-sandbox](04-agent-infrastructure/02-agent-sandbox/)：执行隔离与资源限制
- [ ] [04.03 mcp-server](04-agent-infrastructure/03-mcp-server/)：工具发现和协议调用
- [ ] [04.04 mcp-gateway](04-agent-infrastructure/04-mcp-gateway/)：鉴权、限流和审计
- [ ] [04.05 a2a-protocol](04-agent-infrastructure/05-a2a-protocol/)：Agent 发现与任务委托
- [ ] [04.06 task-scheduler](04-agent-infrastructure/06-task-scheduler/)：队列、并发与重试
- [ ] [04.07 agent-observability](04-agent-infrastructure/07-agent-observability/)：Trace、延迟与成本
- [ ] [04.08 agent-security](04-agent-infrastructure/08-agent-security/)：信任边界和权限校验
- [ ] [04.09 model-gateway](04-agent-infrastructure/09-model-gateway/)：统一接口、降级与预算
- [ ] [04.10 agent-harness](04-agent-infrastructure/10-agent-harness/)：可替换的执行组件

## 实验研究
- [ ] [05.01 agent-benchmark](05-agent-research/01-agent-benchmark/)：任务集、评分器和基线
- [ ] [05.02 memory-evaluation](05-agent-research/02-memory-evaluation/)：记忆正确率与冲突更新
- [ ] [05.03 context-compression](05-agent-research/03-context-compression/)：压缩率与成功率
- [ ] [05.04 tool-selection](05-agent-research/04-tool-selection/)：工具召回与选择准确率
- [ ] [05.05 trajectory-generation](05-agent-research/05-trajectory-generation/)：轨迹质量与复现性
- [ ] [05.06 agent-reinforcement-learning](05-agent-research/06-agent-reinforcement-learning/)：小型环境奖励与策略对照
- [ ] [05.07 test-time-scaling](05-agent-research/07-test-time-scaling/)：采样预算与成功率

## 框架对照
- [ ] [06.01 langgraph](06-framework-comparison/01-langgraph/)：图状态与恢复
- [ ] [06.02 openai-agents-sdk](06-framework-comparison/02-openai-agents-sdk/)：工具、handoff 与 tracing
- [ ] [06.03 crewai](06-framework-comparison/03-crewai/)：角色协作
- [ ] [06.04 google-adk](06-framework-comparison/04-google-adk/)：会话、事件与状态
- [ ] [06.05 smolagents](06-framework-comparison/05-smolagents/)：行动表示与隔离
- [ ] [06.06 implementation-comparison](06-framework-comparison/06-implementation-comparison/)：手写、框架和生产版本对照
