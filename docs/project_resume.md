# 项目介绍：Shopkeeper Brain（掌柜智库）— 智能知识库管理与查询系统

## 一句话概述

基于 **LangGraph** 工作流引擎和**多模态大模型**的智能知识库系统，实现从 PDF 文档自动导入到多路混合检索问答的**端到端知识管理闭环**，专为零售/店铺场景设计的产品知识问答平台。

---

## 技术栈

| 类别 | 技术选型 | 说明 |
|------|----------|------|
| 后端框架 | **FastAPI**（双服务） | 导入服务 :8000，查询服务 :8001 |
| 工作流引擎 | **LangGraph** | 有向无环图编排，状态驱动节点流转 |
| 大语言模型 | **DashScope API（通义千问 Qwen 系列）** | LLM / VLM / 商品名提取 |
| 向量化模型 | **BGE-M3** | 稠密向量 + 稀疏向量混合嵌入 |
| 重排序模型 | **BGE-Reranker-Large** | GPU 加速精细重排 |
| 向量数据库 | **Milvus** | 分布式向量检索 |
| 图数据库 | **Neo4j** | 知识图谱存储与关系遍历 |
| 文档数据库 | **MongoDB** | 对话历史持久化 |
| 对象存储 | **MinIO** | 图片等非结构化数据存储 |
| PDF 解析 | **MinerU** | 复杂 PDF（表格、公式、图片）精准解析 |
| 网络搜索 | **MCP（Model Context Protocol）** | 通义千问 WebSearch MCP |
| 前端 | **HTML + SSE** | 实时流式响应 |
| 并发模型 | **ThreadPoolExecutor** | 多线程批量处理 |

---

## 核心流水线

### 导入流水线（8 节点）

\entry_node -> pdf_to_md_node -> md_img_node -> document_split_node -> item_name_rec_node -> bge_embedding_node -> import_milvus_node -> kg_node
\
### 查询流水线（9 节点，四路混合检索 + 两阶段排序）

\item_name_confirm -> multi_search -+-- search_embedding --+
                                  +-- search_embedding_hyde +
                                  +-- query_kg ------------+
                                  +-- web_search_mcp -----+
                                                         join -> rrf -> rerank -> answer_output
\
---

## 亮点与难点

### 1. 四路混合检索 + 两阶段排序的 RAG 引擎
传统 RAG 仅用向量检索，本系统设计了四路互补策略：
- **向量检索**（稠密+稀疏 BGE-M3）覆盖语义相似度
- **HyDE 假设文档检索**弥补 query-document 表达差异
- **知识图谱遍历**覆盖关系型问题
- **MCP 网络搜索**兜底冷门问题
- 两阶段排序：RRF 基于排名融合消除尺度差异 + BGE-Reranker 交叉编码器精排 + 断崖检测动态截断

### 2. 多模态文档处理管线
从 PDF（MinerU 精准解析表格/公式/图片）-> Markdown -> VLM（Qwen3-VL）图片理解摘要 -> 智能切分（标题层级分割 + 递归切分 + 贪心合并）-> 混合向量化 -> 知识图谱构建，全自动端到端。

### 3. 知识图谱 + 向量数据库协同
实体同时存储在 Milvus（向量语义搜索）和 Neo4j（图结构关系遍历）中。导入时 LLM 提取实体/关系 -> 白名单校验 -> 双写；查询时实体对齐 -> 图遍历（种子节点 + 一跳邻居）-> chunk 回填排序。

### 4. 商品名智能识别五步流程
LLM 提取 -> 混合向量模糊匹配 -> 分数排序对齐（>=0.7 confirmed）-> 差值过滤（>0.15 剔除）-> 兜底（options 备选），解决用户输入不规范、简写、笔误的问题。

### 5. 工程化质量
- **抽象基类模式**：BaseNode 统一日志、异常处理、任务追踪
- **自定义异常体系**：ValidationError / EmbeddingError / Neo4jError 等
- **守卫/兜底设计**：LLM 失败回退文件名、Milvus 异常跳过不阻塞
- **CSR 矩阵解构**：高效处理 BGE-M3 稀疏向量
- **滑动窗口限速**：VLM API 调用速率控制
- **ThreadPoolExecutor 并发**：知识图谱 4 线程并行处理
- **SSE 实时推送**：节点进度 + LLM token 增量 + 答案

---

## 面试常见问题

### Q1: 最大的技术贡献？
主导设计了 LangGraph 驱动的端到端知识库系统，核心是四路混合检索 + 两阶段排序的查询引擎，在召回率和准确率间取得良好平衡。

### Q2: 知识图谱的作用？
解决纯向量检索无法处理的关系型问题。导入时 LLM 提取实体/关系双写 Neo4j + Milvus；查询时种子节点 -> 一跳邻居 -> 加权排序 -> chunk 回填。

### Q3: 商品名识别的难点？
用户输入不规范。方案：LLM 提取 + 混合向量搜索 + 分数对齐（0.7/0.6 双阈值）+ 差值过滤（0.15）+ options 兜底。

### Q4: 遇到的技术挑战？
LLM JSON 不稳定 -> 正则清洗 + 3 次重试 + 安全回退；图片信息丢失 -> VLM 摘要替换；多路检索分数尺度不同 -> RRF 消除尺度差异 + 交叉编码器统一打分。

---

## 技术细节摘要

- **CSR 矩阵**：BGE-M3 稀疏向量通过 indptr/indices/data 解构
- **WeightedRanker**：Milvus 混合检索归一化稠密+稀疏分数到 [0,1]
- **RRF 公式**：score = sum weight / (k + rank)
- **断崖检测**：相邻分数差超阈值截断，动态决定返回文档数
- **贪心合并**：同父标题下短段落向前合并保证 chunk 信息量
- **标题注入**：chunk content = title + \n\n + body
- **MinerU 子进程**：Popen + bufsize=1 + utf-8 实时捕获日志
- **MCP 协议**：openai-agents 库调用阿里云通义千问 WebSearch
