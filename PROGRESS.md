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
### S0 第四课：Pydantic v2 数据建模、校验与序列化

**状态：课程内容及综合质量验收已通过，Git 交付待完成**

#### 1. 核心学习内容

1. **Pydantic BaseModel 与 Field**
   - 使用 BaseModel 定义请求模型和响应模型。
   - 使用 Field 设置字段约束和 description。
   - 理解 Pydantic 模型实例化及运行时校验机制。
   - 理解模型字段定义与业务数据之间的关系。

2. **Required / Optional / Default**
   - 理解必填字段与非必填字段。
   - 区分字段非必填与字段允许 None。
   - 掌握默认值的设置与校验行为。
   - 理解 `Optional`、`None` 和默认值之间的区别。

3. **Nested Model / Enum / Decimal**
   - 使用嵌套 BaseModel 定义复杂请求结构。
   - 使用 `str + Enum` 定义有限状态集合。
   - 使用 Decimal 表示货币金额，避免使用 float 进行金额精度处理。
   - 掌握嵌套模型自动转换及错误路径定位。
   - 使用 `ge` 等约束验证金额边界。

4. **Pydantic Validator**
   - 使用 `field_validator` 实现字段级自定义校验。
   - 理解 before / after 校验模式。
   - 使用 `model_validator(mode="after")` 实现跨字段业务校验。
   - 理解类方法 Validator 与实例方法 Validator 的区别。
   - 掌握 Self 返回类型及模型级校验逻辑。
   - 理解 ValidationError 的 `loc`、`type`、`msg`、`input`。

5. **模型数据转换**
   - 掌握 `model_validate()`，将 Python 对象转换为 Pydantic 模型。
   - 掌握 `model_validate_json()`，校验 JSON 字符串或 bytes。
   - 理解嵌套字典转换、Enum 转换和 Decimal 转换。
   - 理解模型输入校验与模型序列化的区别。

6. **模型序列化与字段输出控制**
   - 掌握 `model_dump()` 和 `model_dump_json()`。
   - 理解 Python mode 和 JSON mode 的输出差异。
   - 理解 Enum、Decimal 在不同序列化模式下的表现。
   - 掌握 `include` 和 `exclude` 的嵌套字段控制。
   - 掌握 `exclude_none`、`exclude_unset`、`exclude_defaults`。
   - 理解字段值为 None、字段未显式传入、字段等于默认值之间的区别。

7. **JSON Schema**
   - 掌握 `model_json_schema()`。
   - 理解 JSON Schema 的 properties、required、default、type。
   - 掌握 minimum、maximum、minLength 等字段约束。
   - 理解 Enum 的 enum 定义。
   - 理解嵌套模型 `$defs` 和 `$ref` 引用关系。
   - 理解 Decimal 字段在 JSON Schema 中的类型表达。
   - 理解自定义 Validator 不一定能完整反映为 JSON Schema 约束。

#### 2. 实践项目

基于订单查询 Demo 完成 Pydantic v2 数据建模与校验。

涉及模型和组件：

- `OrderQueryRequest`
- `OrderQueryResponse`
- `OrderListQueryRequest`
- `OrderFilter`
- `OrderStatus`
- `OrderRecord`
- `OrderService`
- `OrderNotFoundError`

完成的实践内容：

- 单订单查询请求与响应模型。
- 订单列表查询请求模型。
- 用户编号首尾空格清理与空值拒绝。
- 订单状态 Enum 校验。
- Decimal 金额字段约束。
- 最低金额与最高金额的关联校验。
- Python 字典及 JSON 数据转换。
- 模型序列化及字段输出控制。
- JSON Schema 生成与结构检查。
- Service 查询、用户归属校验及业务异常处理。
- 统一订单金额在数据源、TypedDict 和响应模型中的 Decimal 类型。

#### 3. 自动化测试

新增及完善以下测试文件：

- `tests/unit/test_order_schema.py`
- `tests/unit/test_order_list_schema.py`
- `tests/unit/test_order_model_conversion.py`
- `tests/unit/test_order_model_serialization.py`
- `tests/unit/test_order_model_schema_json.py`
- `tests/unit/test_order_service.py`

测试覆盖：

- 必填字段缺失与字段边界校验。
- 空字符串、纯空格和首尾空格清理。
- Required、Optional、None 和默认值。
- 嵌套模型转换与嵌套错误路径。
- Enum 合法值和非法值。
- Decimal 类型与金额边界。
- Model Validator 跨字段关联校验。
- model_validate 和 model_validate_json。
- model_dump 和 model_dump_json。
- include、exclude 及字段输出控制。
- JSON Schema 的 required、default、minimum、maximum、enum、$defs 和 $ref。
- Service 正常查询、订单不存在、用户不匹配。
- 自定义业务异常属性及错误消息。

#### 4. 代码审查

完成以下代码审查：

- Schema 层：模型定义、字段约束、嵌套结构、Enum、Decimal、Validator。
- Service 层：查询逻辑、用户归属校验、Request / Response 使用。
- Exception 层：OrderNotFoundError 异常继承、异常属性和消息。
- Test 层：测试设计、异常断言、参数化测试、数据类型及静态类型问题。

代码审查过程中完成的改进：

- 统一 OrderQueryRequest 和 OrderListQueryRequest 的 user_id 清理规则。
- 将订单响应金额由 float 调整为 Decimal。
- 将订单模拟数据与 OrderRecord 金额类型统一为 Decimal。
- 完善 Service 异常测试，验证异常类型、订单编号和异常消息。
- 使用 model_validate 处理原始字典及非法输入测试，解决 Mypy 静态类型冲突。
- 保留 OrderStatus 的 str + Enum 运行时行为，并针对 Ruff UP042 添加局部规则豁免。

#### 5. 最终质量验证

| 检查项目 | 最终结果 |
|---|---|
| Ruff 静态检查 | 通过，All checks passed |
| Ruff 格式检查 | 通过，24 files already formatted |
| Mypy | 通过，19 source files 无类型错误 |
| 全量 Pytest | 81 passed |
| Pytest 执行时间 | 2.95 秒 |

**最终质量验收：通过**

#### 6. Git 交付状态

- 当前分支：eature/phase-01-python-agent-basics
- 已跟踪代码文件 Diff 第一轮审查：完成。
- 新增测试文件：81 项全量测试通过，已纳入 Git 交付。
- PROGRESS.md 课程记录：已追加，Diff 审查通过。
- Git 暂存：已完成，按文件白名单暂存 9 个文件。
- Git Commit：已完成，课程 Commit SHA：d709765bdd189cb822ee4ce5fc466d4778e3d847。
- Git Tag：已创建 annotated Tag s0-lesson-04，指向课程 Commit。
- 远端 Branch Push：已完成，课程交付时远端 Branch SHA 验证一致：d709765bdd189cb822ee4ce5fc466d4778e3d847。
- 远端 Tag Push：已完成，远端 Tag peeled SHA 验证一致：d709765bdd189cb822ee4ce5fc466d4778e3d847。
- 工作区：课程交付完成后验证为 Clean。

**课程教学、质量验收及 Git 交付均已通过。**

#### 下一步

S0 第四课 Git 交付已完成。后续按照 V5.2 原定学习顺序继续学习，不提前引入 V5.3 内容。
Git 交付完成后，按照 V5.2 原定学习顺序进入下一阶段，不提前引入 V5.3 内容。
