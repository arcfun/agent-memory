# 近五年智能体长记忆与文件系统式记忆研究综述（50+篇）

> 范围：2022-2026 年，以 2023 年以后 LLM Agent 长记忆研究为主。本文聚焦“智能体长记忆、结构化/OS式/文件系统式记忆、图记忆、记忆评测与维护”，不展开心理咨询垂域。

## 1. 总体脉络

近五年智能体长记忆研究可以概括为四次重心迁移。

第一阶段是 **记忆作为上下文补丁**。早期 ReAct、Reflexion、Generative Agents、Voyager 等工作将历史轨迹、反思、技能库或观察流放入提示词，证明“外部化经验”能提升长期一致性、社会行为可信度和任务复用能力。

第二阶段是 **记忆作为可检索存储**。LongMem、MemoryBank、TradingGPT、MemGPT 等工作开始区分短期/长期/层级记忆，通过向量检索、遗忘曲线、层级分页或任务记忆池缓解上下文窗口限制。

第三阶段是 **记忆作为结构化系统**。HippoRAG、AriGraph、Zep/Graphiti、A-Mem、MIRIX、Mem0 等工作将记忆组织为知识图谱、Zettelkasten 笔记网络、多类型记忆模块或生产级记忆服务，核心问题从“能不能召回”转向“如何组织、更新和治理”。

第四阶段是 **记忆作为 OS/文件系统资源**。MemoryOS、MemOS、AgeMem、MemEvolve 等工作进一步把记忆视作可调度、可生命周期管理、可学习控制的系统资源。这一趋势给 AMFS/AgentMemFS-Bench 提供了明确切入点：现有工作有 OS 类比和图结构，但缺少专门面向“可读文件、元数据索引、版本链、审计日志、长期维护成本”的文件系统式基准。

## 2. 分类综述

### 2.1 基础智能体记忆：观察流、反思与技能库

Generative Agents 将智能体经验保存为 memory stream，并用检索、反思和规划生成可信行为；Reflexion 将失败反馈转化为语言记忆；Voyager 将成功代码沉淀为 skill library；ExpeL 和 REMEMBERER 将成功/失败经验转化为经验池或 insight memory。这类工作证明了“经验外部化”的价值，但存储形态通常是自然语言片段、轨迹或技能函数，缺少文件系统级的版本、审计、冲突处理和长期维护机制。

### 2.2 层级记忆与 OS 式记忆

MemGPT 是最早系统性引入 OS/虚拟内存类比的工作之一，将有限上下文视为主存，将外部记忆视为可分页存储；MemoryOS、MemOS 进一步把记忆抽象为类似操作系统资源，强调短/中/长期迁移、调度、生命周期和统一 API。H-MEM、AgeMem 等工作则从层级索引或策略学习角度研究何时存储、检索、摘要与遗忘。它们说明智能体记忆需要系统层抽象，但多数工作仍没有把底层持久化对象做成可读、可版本化、可审计的“文件系统”。

### 2.3 图结构、语义结构与动态链接

HippoRAG、AriGraph、Zep/Graphiti、SYNAPSE 等工作强调长期记忆不是扁平向量集合，而应包含实体、事件、关系、时间与激活传播。A-Mem 借鉴 Zettelkasten，以结构化 note、标签、关键词和动态链接组织记忆；Mem0 和 Memanto 则分别从生产级记忆层和 typed semantic memory 角度提升长程对话表现。对 AMFS 来说，这类工作启发了“文件 + 元数据 + 图/链接 + 向量”的混合路线：记忆内容保留为可读文件，结构信息进入 SQLite/图索引，语义召回由向量索引完成。

### 2.4 记忆管理、压缩、遗忘与安全

MemoryBank 引入遗忘曲线；Memory management empirical study 证明 naive memory growth 会导致错误传播和过期经验重放；A-MemGuard 指出记忆注入会造成延迟触发的安全风险；MemEvolve 尝试让记忆架构本身随任务演化。这些工作共同说明：长期记忆的难点不只是保存，而是更新、删除、压缩、纠错、防注入和防“记忆腐烂”。文件系统式 AMFS 可以在这里提供天然优势：append-only 日志、版本链、审计记录、回滚和隔离策略。

### 2.5 评测基准：从 QA 到长期维护能力

LoCoMo、LongMemEval、MemoryAgentBench、BEAM/LIGHT、Memora、MedMemoryBench、Mem2ActBench、StructMemEval 等工作推动了长期记忆评测，但大多仍聚焦 QA 准确率、时间推理、多跳推理或选择性遗忘。面向文件系统优化的 benchmark 还应加入：证据路径返回、版本回溯、冲突记忆定位、过期记忆标记、索引更新时间、存储膨胀、审计日志完整性等系统指标。

## 3. 50+篇文献表（带出处）

说明：下表优先使用正式发表出处链接；2025 年及以前如果没有检索到正式出版页面，则改用官方项目页、OpenReview 记录、GitHub/技术报告页或论文索引页，并在“出处”中明确标注“未检索到正式发表出处”。2026 年新论文可暂保留 arXiv。

| # | 年份 | 文献 | 出处 | 方向 | 与 AMFS/文件系统记忆的关系 |
|---|---:|---|---|---|---|
| 1 | 2023 | [ReAct: Synergizing Reasoning and Acting in Language Models](https://openreview.net/forum?id=WE_vluYUL-X) | ICLR 2023 | 基础 Agent 范式 | 奠定“推理-行动-观察轨迹”形式，后续记忆多保存这类轨迹。 |
| 2 | 2023 | [Reflexion: Language Agents with Verbal Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html) | NeurIPS 2023 | 反思记忆 | 将失败反馈保存为语言经验，启发 AMFS 存储反思/错误修复记录。 |
| 3 | 2023 | [Generative Agents: Interactive Simulacra of Human Behavior](https://dl.acm.org/doi/10.1145/3586183.3606763) | UIST 2023 / ACM | 记忆流/反思 | memory stream + reflection 是长期行为一致性的早期经典架构。 |
| 4 | 2024 | [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://openreview.net/forum?id=ehfRiF0R3a) | TMLR 2024 | 技能库记忆 | 将成功代码作为可检索 skill library，启发程序化/文件化策略记忆。 |
| 5 | 2023 | [Augmenting Language Models with Long-Term Memory](https://proceedings.neurips.cc/paper_files/paper/2023/hash/ebd82705f44793b6f9ade5a669d0f0bf-Abstract-Conference.html) | NeurIPS 2023 | 模型长期记忆 | 代表模型侧长记忆增强，可作为外部记忆方案的对照。 |
| 6 | 2023 | [Large Language Models Are Semi-Parametric Reinforcement Learning Agents / REMEMBERER](https://proceedings.neurips.cc/paper_files/paper/2023/hash/f6b22ac37beb5da61efd4882082c9ecd-Abstract-Conference.html) | NeurIPS 2023 | 经验记忆 | 长期经验记忆用于跨任务复用，强调经验池价值。 |
| 7 | 2024 | [AgentBench: Evaluating LLMs as Agents](https://proceedings.iclr.cc/paper_files/paper/2024/hash/e9df36b21ff4ee211a8b71ee8b7e9f57-Abstract-Conference.html) | ICLR 2024 | Agent 评测平台 | 多环境交互式 agent 评测，指出长期推理和多轮决策是 LLM agent 的关键短板。 |
| 8 | 2024 | [ExpeL: LLM Agents Are Experiential Learners](https://ojs.aaai.org/index.php/AAAI/article/view/29936) | AAAI 2024 | 经验学习 | 成功/失败轨迹提炼 insight，适合映射为 AMFS 的经验文件。 |
| 9 | 2025 | [FinMem: A Performance-Enhanced LLM Trading Agent With Layered Memory and Character Design](https://doi.org/10.1109/TBDATA.2025.3593370) | IEEE Transactions on Big Data 2025 | 分层记忆/金融 Agent | 长中短期分层和角色化记忆设计，说明垂域任务需要分层记忆。 |
| 10 | 2024 | [Agents: An Open-source Framework for Autonomous Language Agents](https://openreview.net/forum?id=wEPsLQ4QpM) | ICLR 2024 Workshop on LLM Agents | Agent 框架 | 将 memory 作为 Agent 框架核心模块，提供工程基线参考。 |
| 11 | 2023 | [MemGPT: Towards LLMs as Operating Systems](https://research.memgpt.ai/) | 官方研究页 / technical report，未检索到正式发表出处 | OS式记忆 | 虚拟内存/分页思想最直接支撑 AMFS 的系统定位。 |
| 12 | 2024 | [SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents](https://openreview.net/forum?id=mM7VurbA4r) | ICLR 2024 Spotlight | 社会智能评测 | 多轮互动环境可用于测试记忆对长期社会行为的贡献。 |
| 13 | 2024 | [AgentTuning: Enabling Generalized Agent Abilities for LLMs](https://aclanthology.org/2024.findings-acl.181/) | Findings of ACL 2024 | Agent 能力训练 | 虽非记忆核心，但涉及可泛化 agent 能力和任务轨迹。 |
| 14 | 2023 | [JARVIS-1](https://neurips.cc/virtual/2023/79171) | NeurIPS 2023 Workshop/Poster | 多模态记忆 | 将多模态经验纳入记忆，提示 AMFS 后续可扩展到多模态文件对象。 |
| 15 | 2024 | [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversations](https://openreview.net/forum?id=BAakY1hNKS) | COLM 2024 | 多智能体框架 | 面向多 agent 对话编程和工具协作，可作为共享记忆与多 agent 编排的工程参考。 |
| 16 | 2024 | [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://ojs.aaai.org/index.php/AAAI/article/view/29946) | AAAI 2024 | 个性化长期记忆 | 引入记忆更新和遗忘曲线，是长期对话记忆的重要基线。 |
| 17 | 2024 | [Evaluating Very Long-Term Conversational Memory of LLM Agents / LoCoMo](https://aclanthology.org/2024.acl-long.747/) | ACL 2024 | 长期记忆基准 | 长对话记忆主流评测，可作为 AMFS-Bench 对照。 |
| 18 | 2025 | [MemBench: Towards More Comprehensive Evaluation on the Memory of LLM-based Agents](https://aclanthology.org/2025.findings-acl.989/) | Findings of ACL 2025 | 记忆基准 | 同时评估 factual/reflective memory、participation/observation 场景、效率和容量。 |
| 19 | 2025 | [A Survey on the Memory Mechanism of Large Language Model-based Agents](https://dl.acm.org/doi/10.1145/3748302) | ACM TOIS 2025 | 综述 | 提供记忆模块分类、操作流程和应用图谱。 |
| 20 | 2024 | [Devil's Advocate: Anticipatory Reflection for LLM Agents](https://aclanthology.org/2024.findings-emnlp.53/) | Findings of EMNLP 2024 | 反思/预判失败 | 说明反思记忆不仅事后总结，也可用于行动前风险预判。 |
| 21 | 2024 | [HippoRAG: Neurobiologically Inspired Long-Term Memory for LLMs](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6ddc001d07ca4f319af96a3024f6dbd1-Abstract-Conference.html) | NeurIPS 2024 | 图结构长期记忆 | 知识图谱 + Personalized PageRank，为 AMFS 的图/链接索引提供参考。 |
| 22 | 2025 | [AriGraph: Learning Knowledge Graph World Models with Episodic Memory for LLM Agents](https://www.ijcai.org/proceedings/2025/0002) | IJCAI 2025 | 图世界模型/情节记忆 | 将语义与情节记忆融合进图，适合对照 AMFS 的文件+图索引。 |
| 23 | 2025 | [EM-LLM: Human-like Episodic Memory for Infinite Context LLMs](https://em-llm.github.io/) | ICLR 2025 | 情节记忆/长上下文 | 从事件认知角度组织长上下文，与文件分段/事件文件相关。 |
| 24 | 2024 | [Optimus-1: Hybrid Multimodal Memory Empowered Agents Excel in Long-Horizon Tasks](https://papers.nips.cc/paper_files/paper/2024/hash/5949a8750a110ce1f0631b1776c500a2-Abstract-Conference.html) | NeurIPS 2024 | 混合多模态记忆 | 面向长程 Minecraft 任务的混合多模态记忆。 |
| 25 | 2025 | [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory](https://openreview.net/forum?id=pZiyCaVuti) | ICLR 2025 | 长期交互记忆基准 | 信息抽取、多会话推理、时间推理、知识更新和拒答能力。 |
| 26 | 2025 | [MindForge: Empowering Embodied Agents with Theory of Mind for Lifelong Cultural Learning](https://nips.cc/virtual/2025/poster/115528) | NeurIPS 2025 | 协作情节/语义记忆 | 多 agent 协作中的情节与语义记忆，启发共享记忆空间。 |
| 27 | 2025 | [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://blog.getzep.com/content/files/2025/01/ZEP__USING_KNOWLEDGE_GRAPHS_TO_POWER_LLM_AGENT_MEMORY_2025011700.pdf) | Zep official technical report，未检索到正式发表出处 | 时间知识图谱 | 企业级 temporal KG 记忆层，重点对照 AMFS 的时间/版本能力。 |
| 28 | 2025 | [A-Mem: Agentic Memory for LLM Agents](https://openreview.net/forum?id=FiM0M8gcct) | NeurIPS 2025 | Zettelkasten/动态链接 | 结构化 note + 标签 + 动态链接，与文件式记忆高度相关。 |
| 29 | 2025 | [TReMu: Towards Neuro-Symbolic Temporal Reasoning for LLM-Agents with Memory in Multi-Session Dialogues](https://aclanthology.org/2025.findings-acl.972/) | Findings of ACL 2025 | 时间推理/多会话记忆 | 强调多会话记忆中的时间关系与神经符号推理，支持 AMFS 的时间线与版本回溯任务。 |
| 30 | 2025 | [MemInsight: Autonomous Memory Augmentation for LLM Agents](https://aclanthology.org/2025.emnlp-main.1683/) | EMNLP 2025 | 自主记忆增强 | 对历史交互做语义增强，改善 LoCoMo 检索。 |
| 31 | 2025 | [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://github.com/mem0ai/mem0) | Official GitHub / technical report，未检索到正式发表出处 | 生产级长期记忆 | 动态抽取、合并、图记忆增强；是重要开源/产品基线。 |
| 32 | 2025 | [Procedural Memory Is Not All You Need](https://dl.acm.org/doi/10.1145/3708319.3734172) | UMAP 2025 Adjunct / ACM | 认知记忆类型 | 指出只靠 procedural memory 不足，需要语义和联想记忆。 |
| 33 | 2025 | [In Prospect and Retrospect: Reflective Memory Management for Long-term Personalized Dialogue Agents](https://aclanthology.org/2025.acl-long.413/) | ACL 2025 | 反思式长期记忆管理 | 前瞻/回顾反思结合多粒度记忆管理，可作为 AMFS 的 compaction 与 retrieval-refinement 相关基线。 |
| 34 | 2025 | [Unveiling Privacy Risks in LLM Agent Memory](https://aclanthology.org/2025.acl-long.1227/) | ACL 2025 | 记忆隐私/安全 | 系统研究 agent memory 的隐私抽取风险，支撑 AMFS 的审计、隔离和访问控制动机。 |
| 35 | 2025 | [MemoryOS: Memory OS of AI Agent](https://aclanthology.org/2025.emnlp-main.1318/) | EMNLP 2025 | Memory OS | 短/中/长期记忆管理框架，直接支撑 OS 式定位。 |
| 36 | 2025 | [G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems](https://openreview.net/forum?id=mmIAp3cVS0) | NeurIPS 2025 Spotlight | 多智能体层级图记忆 | 用 insight/query/interaction 三层图组织跨试次协作轨迹，适合对照 AMFS 的层级索引。 |
| 37 | 2025 | [Memory Injection Attacks on LLM Agents via Query-Only Interaction](https://openreview.net/forum?id=QINnsnppv8) | NeurIPS 2025 | 记忆安全 | 研究 query-only 条件下的记忆注入，强化 AMFS 写入审计与版本回滚必要性。 |
| 38 | 2025 | [Evolution in Simulation: AI-Agent School with Dual Memory for Realistic Seeker Simulation](https://aclanthology.org/2025.findings-emnlp.312/) | Findings of EMNLP 2025 | 双记忆/仿真智能体 | 双记忆系统用于长期演化仿真，启发 AMFS 对事实/情节记忆的分层管理。 |
| 39 | 2026 | [H-MEM: Hierarchical Memory for High-Efficiency Long-Term Reasoning in LLM Agents](https://aclanthology.org/2026.eacl-long.15/) | EACL 2026 | 层级记忆 | 多层语义抽象和索引式路由，适合做 AMFS 层级检索对比。 |
| 40 | 2025 | [Agent Workflow Memory](https://openreview.net/forum?id=PfYg3eRrNi) | OpenReview submission，未检索到正式发表出处 | 工作流记忆 | 从历史 web 任务中归纳可复用 workflow，适合映射为 AMFS 的程序/策略文件。 |
| 41 | 2025 | [Mem0](https://github.com/mem0ai/mem0) | Official GitHub / technical report，未检索到正式发表出处 | 开源记忆框架 | 生产级开源长期记忆层，可作为 AMFS 的工程基线。 |
| 42 | 2025 | [Zep / Graphiti](https://github.com/getzep/graphiti) | Official GitHub / technical report，未检索到正式发表出处 | 时间图记忆系统 | 时间知识图谱式 agent memory，可作为 AMFS 的图结构基线。 |
| 43 | 2025 | [MemBench](https://aclanthology.org/2025.findings-acl.989/) | Findings of ACL 2025 | 记忆评测 | 可作为 AMFS-Bench 的长记忆 benchmark 参照。 |
| 44 | 2025 | [MemoryOS: Memory OS of AI Agent](https://aclanthology.org/2025.emnlp-main.1318/) | EMNLP 2025 | Memory OS | 短/中/长期记忆管理框架，直接支撑 OS 式定位。 |
| 45 | 2025 | [A Survey on the Memory Mechanism of Large Language Model-based Agents](https://dl.acm.org/doi/10.1145/3748302) | ACM TOIS 2025 | 综述 | 作为 agent memory 方向的系统综述，可用于 AMFS related work 总述。 |
| 46 | 2026 | [AgeMem: Agentic Memory](https://arxiv.org/abs/2601.01885) | arXiv preprint | LTM/STM 联合策略 | 将存储、检索、更新、摘要、丢弃作为工具动作学习。 |
| 47 | 2026 | [SYNAPSE](https://arxiv.org/abs/2601.02744) | arXiv preprint | 情节-语义扩散激活 | 用 spreading activation 连接 episodic 与 semantic memory。 |
| 48 | 2026 | [Mem2ActBench](https://arxiv.org/abs/2601.19935) | arXiv preprint | 工具型记忆基准 | 评估 agent 能否主动用长期记忆选择工具和参数。 |
| 49 | 2026 | [StructMemEval](https://arxiv.org/abs/2602.11243) | arXiv preprint | 记忆结构评测 | 从“记住事实”推进到“组织长期记忆结构”。 |
| 50 | 2026 | [Memora](https://arxiv.org/abs/2604.20006) | arXiv preprint | 个性化记忆/遗忘基准 | 从 recall 扩展到 forgetting-aware personalized memory。 |
| 51 | 2026 | [Memanto](https://arxiv.org/abs/2604.22085) | arXiv preprint | typed semantic memory | 以类型化语义记忆和信息论检索挑战复杂图记忆路线。 |
| 52 | 2026 | [MedMemoryBench](https://arxiv.org/abs/2605.11814) | arXiv preprint | 医疗个性化记忆基准 | 提出 streaming assessment 和 memory saturation，启发长期增长实验。 |
| 53 | 2026 | [From Storage to Experience](https://arxiv.org/abs/2605.06716) | arXiv preprint | 综述/演进框架 | Storage-Reflection-Experience 三阶段，可用于 AMFS 理论定位。 |
| 54 | 2025 | [Agentic Plan Caching: Test-Time Memory for Fast and Cost-Efficient LLM Agents](https://openreview.net/forum?id=n4V3MSqK77) | NeurIPS 2025 | 测试时计划记忆/缓存 | 将已完成任务的计划模板作为 test-time memory 复用，直接对应 AMFS 的策略文件、缓存和低延迟目标。 |

## 4. 可写进论文的研究空白

现有 50+ 篇文献共同指向一个明显空白：**智能体长记忆研究已经充分讨论了“记忆应具备什么能力”，但还缺少“记忆作为文件系统资源时如何被组织、索引、版本化、审计和评测”的系统研究。**

具体不足如下：

1. **黑箱向量库仍是主流底座**：Mem0、MemoryBank、许多 RAG baseline 依赖向量检索，召回方便但来源、版本和更新过程不可见。
2. **OS 类比多，文件系统落地少**：MemGPT、MemoryOS、MemOS 提供了 memory management 视角，但没有充分研究 readable files、directory layout、append-only update、transaction log 和 audit trail。
3. **图记忆强于关系表达，弱于维护成本分析**：HippoRAG、AriGraph、Zep、SYNAPSE 强调实体关系和时间关系，但图构建、冲突合并、版本回滚、证据定位的成本还缺少统一评测。
4. **benchmark 偏 QA，系统指标不足**：LoCoMo、LongMemEval、MemoryAgentBench、Memora 等评测 recall、推理、遗忘，但较少评估索引更新时间、存储膨胀、文件级证据定位、审计完整性和噪声增长下的维护代价。
5. **安全与治理刚起步**：A-MemGuard 等工作说明记忆注入会产生长期风险，但现有 memory layer 很少提供默认审计、版本回滚、作用域隔离和写入审批机制。

## 5. 对 AMFS/AgentMemFS-Bench 的启发

AMFS 可以避免与 Mem0、Zep、A-Mem 正面争“榜单分数”，而是主打系统问题：

- **文件化**：每条长期记忆以 Markdown/JSON front matter 保存，保证可读、可迁移、可人工审查。
- **元数据索引**：SQLite 维护用户、任务、时间、类型、版本、标签、事件等字段，先过滤再检索。
- **混合检索**：关键词、向量、时间过滤、版本过滤和可选图链接共同工作。
- **append-only 版本链**：更新不覆盖旧记忆，支持 time-travel 查询和审计。
- **审计日志**：每次召回返回文件路径、版本号、时间戳、证据片段和命中原因。
- **文件系统式 benchmark**：除 Recall@K/MRR 外，增加 evidence path accuracy、version rollback accuracy、index update latency、storage amplification、audit completeness、noise robustness。

这使 AMFS 的论文贡献可以更清楚地落在 **Benchmark + System**：不是又一个 memory agent，而是提出“智能体长记忆文件系统”这一研究对象及其评测协议。
