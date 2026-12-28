# Agent Engineer Learning Progress

## 1. 项目信息

- 项目名称：Agent Engineer Learning Roadmap
- 当前路线基线：V5.2
- 项目路径：`D:\WKK\Agent\agent-engineer-roadmap`
- 主要语言：Python
- Python 版本：3.12
- 包管理工具：uv
- 学习定位：开发驱动 · 测试贯穿 · 评测闭环 · 工程交付
- 目标方向：Agent Test Development Engineer

## 2. 学习进度

### S0：Python 与 Agent 工程基础

| 学习内容 | 当前状态 | 说明 |
|---|---|---|
| 环境搭建 | 已完成并验收 | 已完成基础开发环境配置 |
| Python 函数、类、类型注解、Pydantic | 已学习并完成练习 | 已完成订单查询 Demo |
| 自定义异常与 pytest 自动化 | 实践及源码审查中 | 尚未记录最终验收 |
| Python 异步编程 | 待开始 | 下一项学习内容 |

### 后续阶段

| 阶段 | 内容 | 状态 |
|---|---|---|
| S1 | LLM API、Prompt、结构化输出 | 待学习 |
| S2 | Tool Calling | 待学习 |
| S3 | RAG 工程 | 待学习 |
| S4 | Agent Runtime、Workflow、LangGraph | 待学习 |
| S5 | 评测工程、自动化测试、质量门禁 | 待学习 |
| Production | API、数据库、部署、安全、可观测性、CI/CD | 待学习 |

## 3. 当前学习任务

当前任务：完成 S0 第二课的自定义异常与 pytest 自动化实践及源码审查。

验收后进入 S0 第三课：Python 异步编程。

重点内容：

- 同步与异步的区别
- async / await
- Coroutine
- Task
- 并发执行
- HTTPX AsyncClient
- Timeout
- Cancellation
- Semaphore
- pytest-asyncio

## 4. 学习状态定义

- 已学习：完成理论学习。
- 已实践：完成对应代码或实验。
- 已验收：能够独立完成任务，并通过约定的验收标准。

不能仅凭阅读课程或运行示例代码，将课程标记为已验收。

## 5. 进度维护规则

1. 本文件是当前学习进度的权威记录。
2. 每次课程结束后，根据实际学习和验收证据更新。
3. 课程知识、实践代码和评审记录放在 `docs/learning-notes/`。
4. 路线结构发生实质变化时，更新 `docs/roadmap/CHANGELOG.md`。
5. 日常进度变化不升级 V5.2 路线版本。
6. 学习阶段和课程数量根据实际掌握情况动态调整。
7. 项目实际路径统一使用 `D:\WKK\Agent\agent-engineer-roadmap`。

- V5.2 原始文档中的旧项目路径仅作为历史资料保留，当前实际仓库路径以本文件记录为准。
