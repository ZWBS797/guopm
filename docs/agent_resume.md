# Shopkeeper Brain（掌柜智库）Agent 项目简历文档

> 文档定位：面向 **AI Agent Engineer / RAG Engineer / LLM Application Engineer** 岗位的项目简历材料。  
> 分析日期：2026-07-17  
> 依据范围：当前仓库代码、已有项目文档、公开岗位 JD 与 Agent 工程趋势资料。

---

## 1. 分析结论

Shopkeeper Brain 是一个面向零售/店铺知识服务场景的 **Agentic RAG 智能知识库系统**。项目已经具备端到端链路：从 PDF/Markdown 文档导入、多模态内容理解、智能切片、混合向量入库、知识图谱构建，到用户查询时的商品识别、历史会话理解、四路混合检索、RRF 融合排序、BGE 精排、SSE 流式回答输出。

从高级 Agent 面试官视角看，这个项目不只是一个普通 RAG Demo，而是一个有工程结构的 Agent/RAG 系统雏形。它最适合包装成：

- **AI Agent 工程项目**
- **企业知识库问答系统**
- **多模态 RAG + GraphRAG 检索增强项目**
- **LangGraph 工作流编排项目**

当前项目的优势是技术链路完整、组件选择贴近市场、导入和查询两侧都有较强工程设计。短板是企业级落地能力还需要补齐，尤其是评测体系、可观测性、权限隔离、DevOps、增量更新、数据治理和安全防护。

---

## 2. 市场招聘要求拆解

结合 2026 年公开岗位和 Agent 工程趋势资料，AI Agent 相关岗位普遍不再只要求“会调用大模型 API”，而是要求候选人能把 Agent 做成稳定、可评测、可观测、可集成的生产系统。

### 2.1 主流岗位关键词

| 能力方向 | 市场常见要求 | 本项目匹配度 |
|---|---|---|
| Agent 工作流编排 | LangGraph、LangChain、AutoGen、CrewAI、Dify、自定义工作流 | 高：项目使用 LangGraph 编排导入和查询流程 |
| RAG/Agentic RAG | 文档导入、切片、Embedding、向量库、混合检索、引用生成 | 高：已实现多路检索、RRF、rerank、Milvus |
| 工具和 MCP 集成 | Tool calling、MCP、外部工具 schema、错误处理 | 中高：已接入通义 WebSearch MCP，仍需工具治理 |
| 后端工程能力 | Python、FastAPI、API、微服务、同步/流式接口 | 高：双 FastAPI 服务，支持 SSE 流式输出 |
| 多模态能力 | PDF、图片、表格、VLM、多模态解析 | 高：MinerU + VLM 图片摘要 + MinIO |
| 结构化知识 | GraphRAG、Neo4j、实体抽取、实体对齐、关系检索 | 高：导入侧构建 KG，查询侧 KG 检索回填 chunk |
| 记忆与会话 | 会话历史、上下文管理、用户意图理解 | 中高：MongoDB 保存历史，商品名识别结合历史 |
| 评测体系 | golden set、回归评测、LLM-as-judge、幻觉检测 | 低：当前缺少系统化评测闭环 |
| 可观测性 | trace、日志、指标、成本、延迟、Agent run 监控 | 中低：已有日志和任务进度，缺少 tracing/metrics |
| 企业安全 | 权限、租户隔离、Prompt Injection 防护、工具白名单 | 低：当前仍偏原型/内部系统 |
| 部署运维 | Docker、CI/CD、K8s、云服务、队列、重试、熔断 | 低到中：代码有服务形态，但缺少标准部署链路 |

### 2.2 对当前项目的岗位定位

推荐简历岗位定位：

```text
AI Agent Engineer / RAG Engineer / LLM 应用工程师
```

推荐项目关键词：

```text
LangGraph, Agentic RAG, Hybrid Search, GraphRAG, Milvus, Neo4j,
BGE-M3, BGE-Reranker, MCP, FastAPI, SSE, MongoDB, MinIO, MinerU, VLM
```

不建议直接写的内容：

- 不建议写“准确率提升 XX%”，当前仓库没有可验证评测数据。
- 不建议写“企业级生产已上线”，当前缺少权限、部署、监控、评测和安全闭环。
- 不建议写“多智能体协作系统”，当前是 LangGraph 工作流和多路检索，并不是完整 planner/executor/critic 多 Agent 架构。

---

## 3. 项目简历版描述

### 项目名称

**Shopkeeper Brain（掌柜智库）｜面向零售场景的多模态 Agentic RAG 知识库系统**

### 项目简介

基于 LangGraph、FastAPI、Milvus、Neo4j、MongoDB、MinIO 和通义千问系列模型，构建面向店铺/零售场景的智能知识库 Agent 系统。系统支持 PDF/Markdown 文档导入、多模态内容理解、知识图谱构建、商品名识别、混合向量检索、GraphRAG 检索、MCP 网络搜索和 SSE 流式问答，实现从知识导入到智能问答的端到端闭环。

### 项目角色

**Agent/RAG 工程开发负责人**

### 技术栈

| 分类 | 技术 |
|---|---|
| 后端框架 | Python, FastAPI |
| Agent 编排 | LangGraph |
| 大模型 | DashScope / Qwen 系列模型 |
| 多模态处理 | MinerU, VLM, Markdown 图片摘要 |
| Embedding | BGE-M3 稠密 + 稀疏向量 |
| Rerank | BGE-Reranker-Large |
| 向量数据库 | Milvus |
| 图数据库 | Neo4j |
| 文档/会话存储 | MongoDB |
| 对象存储 | MinIO |
| 外部工具 | MCP WebSearch |
| 实时响应 | SSE |

---

## 4. 项目内容

### 4.1 系统目标

项目面向零售/店铺知识问答场景，解决以下问题：

- 店铺商品手册、操作说明、规章制度等资料分散，人工查询效率低。
- PDF 文档中包含图片、表格、标题层级等复杂结构，普通文本抽取容易丢失语义。
- 用户提问经常包含商品简称、错别字、省略指代和上下文依赖。
- 单一路向量检索难以覆盖关系型问题、操作步骤问题和冷门信息。

### 4.2 总体架构

```mermaid
flowchart TD
    A[文档上传] --> B[导入 FastAPI 服务]
    B --> C[LangGraph 导入工作流]
    C --> C1[MinerU PDF 转 Markdown]
    C1 --> C2[VLM 图片摘要 + MinIO]
    C2 --> C3[标题层级切片]
    C3 --> C4[商品名识别]
    C4 --> C5[BGE-M3 混合向量]
    C5 --> C6[Milvus Chunk 入库]
    C6 --> C7[LLM 抽取实体关系]
    C7 --> C8[Neo4j + Milvus 实体库]

    U[用户问题] --> Q[查询 FastAPI 服务]
    Q --> G[LangGraph 查询工作流]
    G --> G1[商品名识别与历史会话理解]
    G1 --> G2[四路检索]
    G2 --> V[向量检索]
    G2 --> H[HyDE 检索]
    G2 --> K[知识图谱检索]
    G2 --> W[MCP WebSearch]
    V --> R[RRF 融合]
    H --> R
    K --> R
    R --> RR[BGE Rerank 精排]
    W --> RR
    RR --> O[LLM 生成答案]
    O --> S[SSE 流式输出 + MongoDB 历史]
```

### 4.3 导入流程

导入流程由 LangGraph 编排，核心节点如下：

```text
entry_node
  -> pdf_to_md_node / md_img_node
  -> document_split_node
  -> item_name_rec_node
  -> bge_embedding_node
  -> import_milvus_node
  -> kg_node
```

关键能力：

- 使用 MinerU 将复杂 PDF 解析为 Markdown，支持表格、图片等内容结构。
- 对 Markdown 图片提取上下文，调用 VLM 生成中文摘要，并上传图片到 MinIO。
- 按 Markdown 标题层级切分文档，长内容递归切分，短内容按父标题贪心合并。
- 使用 LLM 从文档标题和前若干 chunk 中识别商品名，并写入商品名向量库。
- 使用 BGE-M3 生成稠密向量和稀疏向量，写入 Milvus。
- 使用 LLM 从 chunk 中抽取实体和关系，清洗后写入 Neo4j，并将实体向量写入 Milvus。
- 导入知识图谱前按 item_name 清理旧数据，保证同一商品重导入的幂等性。

### 4.4 查询流程

查询流程同样由 LangGraph 编排，核心节点如下：

```text
item_name_confirm
  -> multi_search
      -> vector_search
      -> hyde_search
      -> kg_search
      -> web_search_mcp
  -> rrf
  -> rerank
  -> answer_output
```

关键能力：

- 商品名确认节点结合历史会话，使用 LLM 抽取用户真实询问对象。
- 使用 Milvus 商品名库做模糊匹配，对用户输入中的简称、错别字、非标准型号进行对齐。
- 查询侧采用四路召回：
  - BGE-M3 稠密 + 稀疏混合向量检索。
  - HyDE 假设文档检索，降低 query-document 表达差异。
  - Neo4j 知识图谱检索，覆盖关系型和步骤型问题。
  - MCP WebSearch 兜底外部信息。
- 使用 RRF 对本地多路结果按排名融合，降低不同检索分数尺度不一致的问题。
- 使用 BGE-Reranker 对本地和网络文档统一精排，并通过断崖检测动态截断 Top-K。
- 支持 SSE 流式输出模型 delta、进度事件和最终答案。
- 使用 MongoDB 保存用户问题和助手回答，支持会话历史和商品名回填。

---

## 5. 项目亮点

### 5.1 端到端 Agentic RAG 闭环

项目覆盖从知识导入、结构化、向量化、图谱化，到用户查询、检索融合、答案生成的完整链路。相比只做向量检索的 RAG Demo，本项目有完整的导入侧和查询侧工程流程。

面试表达：

> 我没有只做一个问答接口，而是把知识库导入、文档解析、向量入库、知识图谱构建和查询编排打通，形成了端到端 Agentic RAG 闭环。

### 5.2 LangGraph 显式状态机编排

导入和查询都使用 LangGraph 编排，节点之间通过状态对象传递结果。查询图中包含条件路由、并行检索和汇合节点，适合解释 Agent 系统如何从线性 Prompt 调用升级为可维护的工作流。

面试表达：

> 我用 LangGraph 把非确定性的 LLM 调用和确定性的检索、排序、存储逻辑拆成独立节点，使系统更容易扩展、排查和灰度。

### 5.3 多模态文档处理能力

项目支持 PDF 到 Markdown 的解析，并对文档图片做上下文提取和 VLM 摘要，使图片信息可以进入后续切片和检索流程。这个能力解决了普通 RAG 容易丢失图片/表格语义的问题。

面试表达：

> 对包含图片和复杂结构的 PDF，我不是简单抽文本，而是通过 MinerU 保留结构，再用 VLM 给图片补语义摘要，保证图片内容能进入检索链路。

### 5.4 四路混合检索 + 两阶段排序

项目不是单一路向量检索，而是结合：

- 向量检索
- HyDE 检索
- 知识图谱检索
- MCP 网络搜索

然后使用 RRF 融合本地召回结果，再使用 BGE-Reranker 统一精排。这个设计能同时覆盖语义相似、关键词匹配、关系推理和外部补充信息。

面试表达：

> 我把检索拆成四路召回：语义检索解决相似问题，HyDE 解决表达差异，KG 解决实体关系，MCP 搜索做外部兜底；随后用 RRF 和 rerank 做统一排序。

### 5.5 GraphRAG 雏形

导入侧用 LLM 从 chunk 中抽取实体和关系，清洗后写入 Neo4j；查询侧先抽取用户问题实体，再通过 Milvus 实体库对齐，最后在 Neo4j 中找种子节点、一跳关系和相关 chunk。

面试表达：

> 知识图谱不是单独展示，而是参与查询召回：实体抽取后先做向量对齐，再查 Neo4j 一跳关系，最后回填 chunk 进入排序链路。

### 5.6 商品名识别与会话记忆

项目把用户原始问题和历史会话一起交给 LLM 做商品名抽取，并通过商品名向量库做二次确认。对于模糊输入，会返回候选商品让用户确认。

面试表达：

> 零售场景中用户经常用简称或上下文指代商品，所以我在查询入口增加了商品名确认节点，用历史会话 + LLM 抽取 + 向量对齐来提高问题归属的准确性。

### 5.7 服务化与流式体验

项目提供导入服务和查询服务两个 FastAPI 应用。导入服务使用后台任务执行长流程，查询服务支持同步和 SSE 流式响应，并能向前端推送节点进度和模型增量输出。

面试表达：

> 系统不是 notebook，而是可运行的双服务架构。导入任务异步执行，查询支持同步和 SSE 流式输出，前端可以看到 Agent 节点进度和 token 增量。

---

## 6. 项目难点

### 6.1 LLM 输出不稳定

知识图谱构建和商品名识别都依赖 LLM 输出 JSON。LLM 可能输出代码块围栏、空结果、字段缺失、关系类型不合法或实体名过长。

当前解决：

- 对 JSON 代码块做正则清洗。
- 对实体名长度做截断。
- 对实体标签和关系类型做白名单校验。
- 对 LLM 调用增加 3 次重试和安全回退。

仍需完善：

- 使用强结构化输出或 JSON Schema。
- 对非法输出增加自动修复链路。
- 将 LLM 失败样本进入评测集。

### 6.2 多模态 PDF 语义保真

PDF 中的图片、表格和标题层级很容易在普通文本抽取中丢失。项目需要让这些结构进入后续检索。

当前解决：

- MinerU 解析 PDF 到 Markdown。
- Markdown 图片定位上下文。
- VLM 生成图片摘要。
- Markdown 表格线性化。

仍需完善：

- 保留页码、坐标、表格结构和图片引用。
- 在答案中输出可追溯引用。
- 增加解析质量检测和失败重试。

### 6.3 多路检索结果尺度不一致

向量检索、HyDE、KG 和 WebSearch 的结果结构与得分尺度不同，不能直接拼接。

当前解决：

- Milvus 使用 WeightedRanker 归一化稠密/稀疏分数。
- 本地多路召回使用 RRF 按排名融合。
- WebSearch 和本地文档统一进入 BGE-Reranker 精排。
- rerank 后使用断崖检测动态截断。

仍需完善：

- 建立离线评测指标验证不同权重的效果。
- 增加 query intent router，避免所有问题都跑全量检索。
- 引入 citation-aware rerank 和 source trust score。

### 6.4 商品名与实体对齐

用户可能输入简称、错别字、别名或多个商品名。系统需要判断到底咨询哪个商品。

当前解决：

- LLM 抽取商品名。
- BGE-M3 混合向量检索商品名库。
- 通过高/中阈值区分 confirmed 和 options。
- 对多个 confirmed 做分数差过滤。

仍需完善：

- 商品别名库和人工维护入口。
- 多商品对比问题的专用处理。
- 商品名识别评测集。

### 6.5 多存储一致性

项目同时写 Milvus、Neo4j、MongoDB、MinIO。任何一个环节失败都可能造成状态不一致。

当前解决：

- KG 导入前按 item_name 清理旧数据。
- 节点基类统一日志、异常包装和任务进度。
- 部分节点失败时做安全回退。

仍需完善：

- 使用任务队列、补偿任务和死信队列。
- 引入文档版本号和导入事务状态。
- 避免生产环境直接 drop collection。

---

## 7. 简历可直接使用版本

### 7.1 项目经历写法

**Shopkeeper Brain（掌柜智库）｜多模态 Agentic RAG 智能知识库系统**

- 基于 **LangGraph + FastAPI** 设计智能知识库 Agent 工作流，拆分导入图和查询图，实现文档解析、向量入库、知识图谱构建、多路检索、排序和回答生成的端到端闭环。
- 构建多模态文档导入管线，使用 **MinerU** 将复杂 PDF 转换为 Markdown，结合 **VLM** 对图片生成语义摘要，并通过 **MinIO** 管理图片资源，提升图片和表格类知识的可检索性。
- 使用 **BGE-M3** 生成稠密/稀疏混合向量，基于 **Milvus** 设计 chunk、商品名和实体三类向量集合，支持商品名模糊对齐、正文检索和实体检索。
- 设计四路混合检索策略：普通向量检索、HyDE 假设文档检索、Neo4j 知识图谱检索和 MCP WebSearch 兜底；使用 **RRF** 融合本地召回结果，并通过 **BGE-Reranker** 做统一精排。
- 构建 GraphRAG 检索链路：导入侧通过 LLM 抽取实体/关系并写入 **Neo4j**，查询侧进行实体抽取、向量对齐、一跳关系查询和 chunk 回填，用于增强关系型问题回答。
- 实现商品名识别和会话记忆能力，结合历史会话、LLM 抽取和商品名向量库对齐，处理商品简称、模糊输入和上下文指代问题。
- 提供同步和流式查询接口，使用 **SSE** 推送 Agent 节点进度和模型增量输出，并通过 **MongoDB** 持久化会话历史。

### 7.2 简短版项目描述

```text
Shopkeeper Brain 是一个基于 LangGraph 的多模态 Agentic RAG 知识库系统。
项目实现 PDF/Markdown 文档导入、VLM 图片摘要、BGE-M3 混合向量化、
Milvus 向量检索、Neo4j 知识图谱检索、MCP WebSearch 兜底、
RRF 融合排序、BGE rerank 精排和 SSE 流式回答，形成从知识导入到智能问答的端到端闭环。
```

### 7.3 面试开场介绍

```text
这个项目是一个面向零售商品知识库的 Agentic RAG 系统。我主要关注两条链路：
第一条是导入链路，把 PDF/Markdown 通过 MinerU、VLM、切片、BGE-M3 向量化和 Neo4j 图谱构建处理成可检索知识；
第二条是查询链路，用 LangGraph 编排商品名确认、向量检索、HyDE、知识图谱、MCP WebSearch、RRF、rerank 和答案生成。
项目难点主要在多模态文档语义保真、多路检索融合、商品名/实体对齐，以及多存储一致性。
```

---

## 8. 企业级落地需要完善的功能

### P0：上线前必须补齐

| 模块 | 当前状态 | 企业级要求 | 建议方案 |
|---|---|---|---|
| 权限与租户隔离 | API 基本开放，CORS 允许全部来源 | 用户、角色、租户、知识库隔离 | 增加 JWT/OAuth2、RBAC、tenant_id，并在 Milvus/Neo4j/Mongo/MinIO 全链路隔离 |
| 增量导入 | chunk collection 存在 drop collection 风险 | 支持单文档更新、删除、回滚 | 引入 document_id、version、chunk_id 稳定生成和软删除机制 |
| 评测体系 | 缺少系统化 eval | RAG/Agent 回归评测、上线门禁 | 建立 golden set，评测检索召回率、答案忠实度、引用准确率和拒答质量 |
| 可观测性 | 有日志和 SSE 进度 | trace、metrics、cost、latency、error rate | 接入 OpenTelemetry/LangSmith 类 tracing，记录每个节点耗时、token、成本和召回结果 |
| 安全防护 | 缺少 Prompt Injection 和工具治理 | 输入输出校验、工具白名单、敏感信息保护 | 增加 MCP 工具 allowlist、schema validation、PII 脱敏、prompt injection 检测 |
| 任务可靠性 | FastAPI BackgroundTasks | 长任务可靠执行、失败重试 | 使用 Celery/RQ/Kafka 等队列，增加重试、超时、死信队列和任务持久化 |
| 部署运维 | 代码可运行，但缺少部署标准 | Docker、CI/CD、健康检查、配置管理 | 提供 docker-compose/K8s manifest，加入 health check、readiness probe、secret 管理 |
| API 契约 | 部分返回结构较灵活 | 统一错误码和响应模型 | 完善 Pydantic schema，定义 SSE event contract 和错误分类 |
| 引用与溯源 | prompt 中有 chunk 信息，但答案引用不足 | 企业知识库必须可追溯 | 保存页码、文件 URL、图片 URL、chunk_id，答案输出引用来源 |
| 自动化测试 | 有测试文件和 notebook，但不完整 | 单测、集成测试、回归测试 | 对切片、商品名识别、RRF、rerank、KG 查询和 API 增加 pytest |

### P1：增强生产效果

- 增加 query router，根据问题类型选择向量检索、KG、WebSearch 或组合策略，降低延迟和成本。
- 增加检索缓存、embedding 缓存和语义缓存，减少重复调用。
- 支持 BM25/全文检索，与 BGE-M3 混合检索互补。
- 对 rerank 模型做独立服务化，支持 GPU 资源隔离和批处理。
- 建立商品别名库、实体别名库和人工纠错后台。
- 加入用户反馈闭环，把低质量回答和人工修正写入评测集。
- 完善知识图谱 schema 治理，区分设备、部件、操作、步骤、工具、风险等实体类型。
- 增加文档解析质量检测，如空文本、乱码、图片缺失、表格丢失告警。

### P2：高级 Agent 能力演进

- 从固定工作流升级为 planner/router/executor/critic 的多 Agent 架构。
- 对工具调用增加计划、执行、反思和回滚机制。
- 支持 Human-in-the-loop 审核高风险回答或外部工具动作。
- 支持多模型路由：低成本模型处理简单任务，高能力模型处理复杂推理。
- 增加跨知识库检索和多租户知识空间联邦搜索。
- 增加主动学习能力，自动发现未命中问题并推荐导入资料或修复知识。

---

## 9. 面试官视角评价

### 9.1 项目优势

- 项目覆盖 Agent 工程中最核心的能力：编排、检索、工具、记忆、流式输出和服务化。
- 技术栈与市场 JD 匹配度高，尤其是 LangGraph、RAG、MCP、FastAPI、Milvus、Neo4j。
- 导入侧和查询侧都有业务闭环，不是孤立的模型调用。
- 有较多工程防御设计，包括节点基类、异常包装、JSON 清洗、实体白名单、重试和任务进度。

### 9.2 面试风险

- 如果被追问线上指标，目前没有评测数据支撑。
- 如果被追问企业级部署，目前缺少 Docker、CI/CD、权限、监控和安全治理。
- 如果被追问多 Agent，目前应诚实表述为 LangGraph 工作流和 Agentic RAG，而不是完整多 Agent 协作系统。
- 如果被追问数据一致性，需要说明当前是原型级处理，企业落地会改成版本化增量导入和补偿任务。

### 9.3 推荐最终定位

当前项目适合定位为：

```text
中高级 AI Agent / RAG 应用工程项目，具备生产化雏形，但仍需补齐企业级治理能力。
```

如果补齐评测、观测、权限、部署和数据治理，可进一步定位为：

```text
企业级 Agentic Knowledge Platform / 企业知识库 Agent 平台。
```

---

## 10. 参考资料

- [LangChain: State of Agent Engineering, 2026-06-12](https://www.langchain.com/state-of-agent-engineering)
- [SPECTRAFORCE: Agentic AI Developer, 2026-07-02](https://spectraforce.com/careers/jobs/agentic-ai-developer-remote-usa-490685)
- [Randstad AI Agent 工程师岗位，2026-05-03](https://www.crawljobs.com/zh/o/ai-agent-gong-cheng-shi/8bdc5d0aad53e1f)
- [Randstad Digital / IT Jobs Watch: Machine Learning Engineer, 2026-05-03](https://www.itjobswatch.co.uk/jv/Randstad-Digital/Machine-Learning-Engineer-Job-London-Area-UK-4zwy9o)
