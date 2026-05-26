# 近五年智能体长记忆与文件系统式记忆研究综述

## 1. 问题背景

大语言模型智能体从单轮问答走向长期协作后，核心瓶颈不再只是上下文窗口长度，而是如何把跨会话经验转化为可维护、可检索、可更新、可审计的长期记忆系统。近五年研究大致经历了三条演进路线：

1. **从上下文扩展到长期记忆**：LongMem、MemoryBank、Generative Agents 等工作证明，外部记忆可以缓解上下文窗口限制，并支持持续交互。
2. **从纯向量检索到结构化组织**：MemGPT、HippoRAG、A-Mem、Mem0 等工作开始引入层级记忆、图结构、动态链接、记忆更新与生产级记忆管理。
3. **从组件方案到系统/OS 抽象**：MemGPT、MemoryOS、MemOS 等工作把记忆看作类似操作系统中的可调度资源，强调生命周期、权限、路由、压缩、审计和跨任务复用。

对“面向智能体长记忆的文件系统优化”而言，关键研究空白是：现有系统往往强调“存得多、召回准”，但缺少类似文件系统的**可读存储格式、元数据索引、版本链、时间回溯、可审计访问日志和规模增长下的维护机制**。

## 2. 代表性研究脉络

### 2.1 记忆流、反思与经验保持

**Generative Agents (UIST 2023)** 提出了面向可信行为模拟的记忆流架构。智能体持续记录自然语言观察，通过检索、反思和规划生成行为；论文的消融实验表明 observation、planning、reflection 都对行为可信度有关键作用。它的贡献在于把“完整经验记录 + 高层反思 + 动态检索”作为智能体长期行为一致性的基础，但记忆组织仍偏向自然语言流，缺少文件系统级版本、权限和审计抽象。

**Reflexion (NeurIPS 2023)** 将外部反馈或自我反馈转化为语言反思，作为后续尝试的长期经验。它展示了不更新模型参数也能通过“语言化经验”提升顺序决策、代码和推理任务表现。对文件系统式记忆的启发是：长期记忆不应只保存事实，还应保存失败原因、修正策略和任务后反思；但 Reflexion 本身没有解决记忆规模增长后的组织、检索和生命周期问题。

**MemoryBank (AAAI 2024)** 面向长期对话，提出记忆更新和基于艾宾浩斯遗忘曲线的记忆衰减机制。该工作明确把长期用户交互中的“选择性记住/遗忘”作为记忆系统能力，但其记忆仍主要服务个性化对话，缺少对文件级证据、版本追踪和审计性的系统设计。

### 2.2 层级记忆与操作系统式上下文管理

**MemGPT (arXiv 2023 / COLM 2024)** 是 OS 式智能体记忆的标志性工作。它借鉴操作系统虚拟内存思想，把有限上下文窗口视为主存，把外部存储视为可分页的长期记忆，通过函数调用和中断机制让智能体主动管理上下文。MemGPT 的贡献是把“上下文管理”从静态拼接提升为智能体可操作的内存层次，但它更接近上下文虚拟化系统，尚未把长期记忆落到可读文件、版本链、审计日志和文件系统优化问题上。

**MemoryOS (2025)** 进一步提出面向 AI Agent 的 Memory Operating System，通常采用短期、中期、长期多层记忆结构，强调热度、迁移、压缩和持久化管理。该路线的意义是把记忆管理抽象为系统层能力，但相关工作多以框架设计和对话任务为主，对底层存储布局、文件格式、索引维护成本和可审计证据定位的讨论仍不足。

**MemOS (2025)** 将记忆提升为 AI 系统中的一等资源，提出 MemCube、MemScheduler、MemOperator、MemLifecycle 等模块，把明文记忆、激活记忆和参数记忆纳入统一管理空间。它代表了更宏观的 Memory OS 方向：记忆不只是 RAG 外挂，而是可调度、可迁移、可治理的系统资源。对本文方向而言，MemOS 提供了系统愿景，但仍留下一个更具体的问题：如果长期记忆首先以明文/文件/元数据索引形式落地，如何设计可复现、可评测、低成本的文件系统式基线？

### 2.3 图结构、关系记忆与动态链接

**HippoRAG (NeurIPS 2024)** 受海马索引理论启发，将 LLM、知识图谱和 Personalized PageRank 结合，用图结构组织新经验。它在多跳问答中相较传统 RAG 有显著提升，并能以更低成本替代部分迭代检索。该工作说明，长期记忆需要关系结构，而不是孤立向量块；但知识图谱构建成本、实体抽取误差、图更新代价和原文证据追踪仍是工程难点。

**A-Mem (2025)** 借鉴 Zettelkasten 卡片盒方法，构建可动态链接、可演化的 agentic memory。新增记忆时，系统生成结构化 note，并分析历史记忆建立链接；新记忆还可触发旧记忆的上下文描述和属性更新。它非常接近“文件系统式记忆”的思想：每条记忆像可读笔记，笔记之间有链接和标签。但 A-Mem 更强调 agentic 动态组织，较少把底层文件系统属性，如 append-only、版本链、目录布局、索引刷新、审计日志，作为研究对象。

**Mem0 (2025)** 面向生产级 AI Agent 长期记忆，提出动态抽取、合并、检索显著信息的可扩展架构，并包含图记忆增强版本。其论文在 LoCoMo 上报告了相较多类基线的准确率、延迟和 token 成本优势，说明长期记忆系统必须同时优化效果和部署成本。Mem0 的不足是其核心目标偏产品化记忆层，文件可读性、版本回溯和研究型可审计指标仍有进一步展开空间。

### 2.4 长期记忆评测与基准

**LoCoMo (2024)** 是长期对话记忆评测的重要基准，构造多达 35 个 session、平均约 300 turns 的长期对话，并测试 QA、事件总结和多模态生成。实验显示，长上下文 LLM 和 RAG 都仍显著落后于人类，尤其在长程时间和因果动态理解上困难明显。LoCoMo 的价值在于让长期记忆从 demo 走向 benchmark，但它主要围绕对话 QA，不直接评估文件系统式能力，如证据路径、版本回滚、审计完整性、更新代价和噪声增长下的存储维护成本。

**Memora / MedMemoryBench 等 2026 年新基准** 开始关注遗忘、记忆饱和、个性化医疗代理等更细粒度问题。它们表明长期记忆评测正在从“是否召回”走向“何时遗忘、如何不被旧记忆误导、如何在敏感领域保持一致性”。这类工作对文件系统式记忆有直接启发：评测指标不应只有 Recall@K，还应包括过期记忆处理、冲突版本识别、证据可追溯性和长期维护成本。

**From Storage to Experience (2026 survey)** 将智能体记忆演进概括为 Storage、Reflection、Experience 三阶段：先保存轨迹，再提炼轨迹，最后抽象可迁移经验。对本课题而言，文件系统式记忆可以定位在 Storage 到 Reflection 的基础设施层：先把长期经验组织为可读、可索引、可回溯、可审计的稳定载体，再支持后续经验抽象。

## 3. 与文件系统优化直接相关的研究启发

### 3.1 记忆应从黑箱向量库变成可治理的数据资产

纯向量 RAG 的优势是实现简单、召回速度可接受，但长期运行后会遇到四类问题：来源不可见、版本不可追、冲突难处理、删除/遗忘难审计。MemGPT 和 MemOS 的 OS 类比说明，记忆需要生命周期管理；A-Mem 的 note/link 设计说明，记忆需要可读结构；Mem0 的生产级评测说明，记忆系统必须同时考虑成本和延迟。因此，文件系统式记忆可以主打“可治理性”：每条记忆既可被模型检索，也可被人检查、修改、回滚和迁移。

### 3.2 元数据过滤 + 语义检索是可解释与效率的折中

HippoRAG 和 Mem0 说明，单纯相似度检索不足以处理多跳、时间和关系问题；但完整图构建又增加维护成本。一个折中方案是：以文件系统保存完整记忆，以 SQLite/FTS 保存元数据和关键词索引，以向量库保存语义索引；检索时先用用户、任务、时间、类型、版本状态等元数据缩小候选集，再做语义召回和 rerank。这样既保留可读原文，又避免全库向量扫描。

### 3.3 Append-only 与版本链适合长期记忆审计

长期智能体会不断修正偏好、项目状态和任务结论。如果直接覆盖旧记忆，系统无法解释“为什么过去那样回答、现在这样回答”。文件系统式 AMFS 应采用 append-only 更新：新版本写新文件，旧版本保留 `superseded_by` 指针；查询可选择 latest-only 或 time-travel 模式。这个设计把智能体记忆从“当前事实集合”扩展为“随时间演化的证据历史”。

### 3.4 Benchmark 应覆盖文件系统能力，而不仅是 QA 准确率

现有长期记忆基准多关注问答准确率、总结质量或多跳能力。面向文件系统优化的 benchmark 应增加以下任务：

- **事实回忆**：能否找回长期用户偏好、项目事实。
- **时间线追踪**：能否按时间恢复事件序列。
- **版本回溯**：能否识别旧版本被哪个新版本替代。
- **冲突记忆检测**：能否发现两个记忆记录互相矛盾。
- **证据定位**：能否返回原始文件路径、时间戳、版本号和证据片段。
- **噪声鲁棒性**：无关记忆增长后召回和延迟如何变化。
- **维护成本**：新增记忆、更新索引、压缩归档的时间和存储开销。

## 4. 当前研究不足

1. **缺少文件系统级抽象**：已有工作多讨论记忆层、图记忆或 OS 类比，但很少把目录结构、文件格式、版本链、索引刷新和审计日志作为核心研究对象。
2. **可解释性多停留在返回文本片段**：许多系统能返回 retrieved chunks，但不能完整回答“这条记忆从何而来、何时写入、被谁更新、是否已过期、是否被新版本替代”。
3. **长期维护成本评估不足**：当前指标偏重 accuracy 和 token cost，较少系统评估 memory growth 下的索引更新时间、存储膨胀、碎片化、压缩损失和检索退化。
4. **遗忘与更新缺少审计约束**：MemoryBank 等工作引入遗忘机制，但在敏感或长期协作场景中，遗忘本身也应可解释、可追溯。
5. **benchmark 与系统贡献脱节**：LoCoMo 等基准推动了长期对话评测，但还没有专门面向“agent memory filesystem”的标准任务集合。

## 5. 对 AMFS/AgentMemFS-Bench 的定位建议

基于上述文献，AMFS 可以定位为：**面向智能体长记忆的 local-first、append-only、metadata-indexed、audit-ready 文件系统式记忆层**。它不与 MemGPT、Mem0、HippoRAG 正面竞争“谁的对话分数最高”，而是补齐它们较少覆盖的系统问题：

- 记忆文件可读、可迁移、可人工审查。
- 元数据、关键词、向量和可选图链接共同服务检索。
- 每次更新保留版本链，支持时间旅行式查询。
- 每次检索生成审计记录，返回证据路径和调用理由。
- benchmark 明确评测长期维护、版本回溯、证据定位和噪声增长。

论文贡献可以表述为：

1. 提出 agent memory filesystem 的问题定义和操作模型。
2. 实现 AMFS 原型，融合 Markdown/JSON front matter、SQLite 元数据索引、语义索引和审计日志。
3. 提出 AgentMemFS-Bench，覆盖长期记忆文件系统特有任务。
4. 与 VectorRAG、MemGPT-style hierarchical memory、HippoRAG-style graph memory、Mem0/A-Mem-style structured memory 做对比和消融。

## 6. 参考文献与链接

- Park et al. Generative Agents: Interactive Simulacra of Human Behavior. UIST 2023. https://research.google/pubs/generative-agents-interactive-simulacra-of-human-behavior/
- Shinn et al. Reflexion: Language Agents with Verbal Reinforcement Learning. NeurIPS 2023. https://arxiv.org/abs/2303.11366
- Wang et al. Augmenting Language Models with Long-Term Memory. arXiv 2023. https://arxiv.org/abs/2306.07174
- Packer et al. MemGPT: Towards LLMs as Operating Systems. arXiv 2023 / COLM 2024. https://arxiv.org/abs/2310.08560
- Zhong et al. MemoryBank: Enhancing Large Language Models with Long-Term Memory. AAAI 2024. https://ojs.aaai.org/index.php/AAAI/article/view/29946
- Maharana et al. Evaluating Very Long-Term Conversational Memory of LLM Agents / LoCoMo. arXiv 2024. https://arxiv.org/abs/2402.17753
- Gutiérrez et al. HippoRAG: Neurobiologically Inspired Long-Term Memory for LLMs. NeurIPS 2024. https://arxiv.org/abs/2405.14831
- Li et al. A Survey on the Memory Mechanism of Large Language Model based Agents. arXiv 2024. https://arxiv.org/abs/2404.13501
- Gao et al. Memory Sharing for Large Language Model based Agents. arXiv 2024. https://arxiv.org/abs/2404.09982
- Xu et al. A-MEM: Agentic Memory for LLM Agents. arXiv 2025. https://arxiv.org/abs/2502.12110
- Chhikara et al. Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory. arXiv 2025. https://arxiv.org/abs/2504.19413
- Kang et al. Memory OS of AI Agent. arXiv 2025 / EMNLP 2025. https://arxiv.org/abs/2506.06326
- MemOS: A Memory OS for AI System. arXiv 2025. https://huggingface.co/papers/2507.03724
- Hu et al. Memory in the Age of AI Agents. arXiv 2025. https://arxiv.org/abs/2512.13564
- Luo et al. From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms. arXiv 2026. https://arxiv.org/abs/2605.06716

