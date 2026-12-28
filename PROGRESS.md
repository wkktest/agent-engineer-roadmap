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
## ========================= 学习进度 勿动，只能手动追加 ========================
## 6. 学习进度

 ### S0 第二课：Python 自定义异常与 pytest 自动化测试

**状态：已验收**

#### 核心学习内容

1. **Python 自定义异常**
   - 理解 Python 异常继承体系。
   - 通过继承 `Exception` 实现业务自定义异常。
   - 使用 `__init__()` 保存异常上下文。
   - 使用 `raise` 主动抛出业务异常。

2. **异常处理与职责分离**
   - 理解 `raise` 与 `print()` 的区别。
   - 理解异常传播机制。
   - Service 层负责识别和抛出业务异常，上层负责异常处理与表现。
   - 理解业务异常与业务逻辑之间的职责边界。

3. **Pydantic 数据模型**
   - 使用 `BaseModel` 定义请求和响应模型。
   - 使用 `Field` 设置字段约束。
   - 掌握 `min_length`、`ge` 等字段校验。
   - 理解 Pydantic 运行时数据校验机制。

4. **TypedDict 静态类型检查**
   - 使用 `TypedDict` 描述字典结构。
   - 理解 TypedDict 与 Pydantic BaseModel 的区别。
   - 理解静态类型检查与运行时数据校验的区别。
   - 使用 MyPy 检查 Python 类型问题。

5. **pytest 自动化测试**
   - 使用 Fixture 管理测试依赖。
   - 理解 Fixture 默认的 `function` 作用域。
   - 使用 `pytest.raises()` 验证异常。
   - 使用 `pytest.mark.parametrize` 实现参数化测试。
   - 理解测试用例之间的数据隔离问题。

6. **测试数据与共享状态**
   - 理解模块级全局变量的共享特征。
   - 理解 Fixture 重新创建实例不代表全局变量自动重置。
   - 识别共享可变状态导致的测试污染风险。

#### 实践项目

实现订单查询 Service：

- 自定义异常：`OrderNotFoundError`
- 请求模型：`OrderQueryRequest`
- 响应模型：`OrderQueryResponse`
- 内部订单结构：`OrderRecord`
- 业务服务：`OrderService`
- 自动化测试：`tests/unit/test_order_service.py`

#### 验收结果

| 检查项目 | 结果 |
|---|---|
| Ruff 静态检查 | 通过 |
| Ruff 格式检查 | 通过 |
| MyPy 类型检查 | 7 个源文件无问题 |
| pytest | 6 passed |
| 代码格式 | 14 files already formatted |

**最终验收：通过**

#### 下一步

进入 S0 第三课：Python 异步编程。


### S0 第三课：Python 异步编程与并发工程实践

**状态：已验收**

#### 学习内容

- 同步与异步编程基础
- Coroutine、async / await
- asyncio.run()
- asyncio.create_task()
- asyncio.gather()
- asyncio.Semaphore
- asyncio.wait_for()
- Task Cancellation
- HTTPX AsyncClient
- 异步 HTTP 请求异常处理
- pytest-asyncio
- httpx.MockTransport

#### 实践内容

- 实现异步任务创建与调度
- 使用 gather 实现多个任务并发执行
- 使用 Semaphore 限制并发数量
- 实现异步任务取消和资源清理
- 实现异步任务超时控制
- 使用 HTTPX AsyncClient 执行异步请求
- 实现 HTTP 超时、状态错误和请求异常处理
- 使用 MockTransport 隔离 HTTP 单元测试
- 使用 pytest-asyncio 验证异步逻辑

#### 代码审查

- 完成 async_basics.py 源码审查
- 完成 async_http.py 源码审查
- 完成异步基础测试审查
- 完成 HTTP 异步测试审查
- 补充 Cancellation 单元测试
- 补充 RequestError 单元测试

#### 最终质量验证

- Ruff 静态检查：通过
- Ruff 格式检查：通过
- Mypy：14 source files 检查通过
- Pytest：17 passed
- 异步基础专项测试：7 passed
- HTTP 异步专项测试：4 passed
- 全项目自动化测试：17 passed

**最终验收：通过**

#### 下一步

进入 S0 第四课，按照 V5.2 学习路线继续学习。
