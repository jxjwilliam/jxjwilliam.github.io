### AIGC: AutoDL（国内），RunPod（海外)

#### ai-invoices (智能发票处理 AgenticAP)

- 将 PDF、Excel 和图片发票转换为结构化字段，使用 LLM 处理不同供应商模板。
- 扩展目标：包括总账（GL）编码、审批和 ERP 交接（目前处于路线图规划中）。
- 自我修正验证：失败的检查可触发替代提取策略，在将项目发送给人工审查之前进行。
- 重复控制：使用内容哈希和版本控制跳过或控制重新处理。
- 弹性：运行时行为的可插拔式配置。
- Pydantic, SqLAlchemy, Asyncpg, Alembic, PGVector
- Llama-Index, PaddleOCR, PaddlePaddle, Sentence-Transformers, Docling
- Pandas, Pillow
- FastAPI, Uvicorn, PostgreSQL


#### ai-documents (智能文档平台 AgenticOmni)

- 企业级 AI 文档智能平台，基于 ETL 到 RAG 流水线架构，将多格式文档（PDF、DOCX、TXT、图片等）转化为可检索的知识库。
- 提供文档上传、异步处理、智能分块、RAG 检索、多租户隔离、恶意软件扫描及内容去重功能
- 支持企业工作流自动化、治理仪表盘（使用统计、成本、日志）、人工审核队列（Human-in-the-Loop）及插件生态系统。

- 文档解析：支持 PDF（Docling）、DOCX（python-docx）、TXT 及图片/扫描件解析；具备表格提取、实体关系抽取、关键条款识别及元数据提取能力。
- OCR 与内容理解：集成 PaddleOCR 和 Tesseract 进行光学字符识别；支持语言检测；具备文档结构理解及版本控制能力。
- RAG 检索：混合搜索（向量、关键词、元数据）；支持知识图谱 RAG（Graph RAG）以增强上下文检索；具备上下文窗口优化及块选择压缩。
- 多代理编排：支持文档、提取、合规、摘要等代理的协作框架；具备任务规划、编排及记忆/知识保留机制。
企业集成：提供 SharePoint、Google Drive、电子邮件等连接器；支持 Jira、Slack、Salesforce、SAP、Notion 等（计划中）。
- 治理与安全：细粒度权限控制（RBAC）、审计日志、模型网关（多模型支持）、成本监控及合规性审计。
- 自动化工作流：可视化工作流构建器（计划中）；复杂业务流程自动化引擎。

#### auto-bidder (智能投标助手AutoBidder)

- **结合知识库检索与 AI 生成提案，辅助投标和业务开发。**
- 辅助投标和业务开发，结合知识库检索与 AI 生成提案，将提案撰写时间从 30 分钟缩短至 2 分钟。
- 监控采购机会，评估投标匹配度，生成提案内容，管理提交工作流。
- 提供多智能体系统以协调自主代理，实现实时决策（秒级判断投/不投）。
- 提供分析仪表板以跟踪关键绩效指标（KPI）、转化漏斗和业务智能。
- 支持政府采购合规（ISC-aligned）及企业买家/供应商的自动化投标。

- 多智能体系统：协调自主代理进行提案生成与任务编排。
- 实时决策：基于 RAG 检索与 AI 生成，实现秒级投/不投决策。
- 提案起草：利用 LLM 融合项目需求、用户作品集、经验与优势生成定制提案。
- 自动提交与跟进：计划中的端到端投标生命周期管理（目前为手动发现与提交）。
- 自我学习系统：计划中的基于胜/败分析的持续改进机制。
- 知识库管理：支持文档上传与检索，用于提案生成上下文。
- 策略配置：支持语调/重点的策略模板配置。
- 关键词过滤：支持基于关键词的项目发现与提案生成信号增强。
- 聊天助手：提供自然语言交互以辅助项目发现与技能分析。
- 数据分析：提供总提案数、胜率、总收入、平均响应时间等 KPI 及趋势分析。


#### lian-huan-ai (AIGC 图片) 

- 批量循环随机生成单幅中国传统白描连环画作品，配套一段简短历史故事解说文案
- 随机选择《三国演义》连环画绘画风格的图像生成 (朱光玉, 李铁生画风)
- 随机选择解说风格（如林汉达或高阳文风）
- 支持多种后端生成图像，包括本地 ComfyUI、RunningHub、VideoGen、Replicate 等。
- Cloudflare R2 (S3 兼容)，存储生成的图像及元数据

#### wenyan2video (AIGC 视频)

- 文言文视频流水线: 将文言文故事改写、配音、生成画面并剪辑成视频。
- 将文言文历史故事改写、配音、生成画面并剪辑成短视频，供抖音/小红书/视频号等平台分发
- LLM 集成：集成 DeepSeek 模型进行文言文转脚本处理。
- TTS 集成：集成 Edge-TTS 服务进行语音合成。
- AIGC 集成：集成本地 ComfyUI (VideoGen, Seedance)进行图像生成。
- 视频处理集成：集成 FFmpeg 进行视频合成。



#### Site-ChatBot-Wiki 聊天机器人

- 企业文档经过优化以支持检索 llm-wiki，并可加载到 AI 助手或自定义聊天机器人后端作为知识库。
- 文档生成, 上下文聚合、意图识别和检索上下文打包。护栏逻辑，重建上下文。
- 护栏逻辑：强制执行仅基于网站内容回答、未知时承认并提供升级路径、不编造价格或政策等规则。

#### jinyong-lora-1: 微调 Qwen/Qwen2.5-7B-Instruct 模型

- 金庸武侠 Fine-tune QLoRA, 根据15篇金庸武侠小说训练的LoRA模型，基于Qwen 2.5
- Kaggle 数据集 jinyong-wuxia，包含金庸全部 15 部
- AutoDL (NVIDIA RTX 4090)
- GGUF/Ollama
- 将微调后的 LoRA 权重合并为全量模型，并导出为 GGUF 格式以便在 Ollama 中运行

#### wuxia-jiangyunxing-2: 提取中文武侠漫画 PDF（姜云行金庸作品插画集）中的图文内容

姜云行 金庸武侠小说插图, 百度上的姜云行的金庸武侠小说插图， 借助AutoDL云服务RTX4090 GPU， 用OCR提取文字和插图

```
本地：PDF → JPEG → 分割。
云端GPU：OCR 识别 → 文本传输回本地。
本地：翻译 → 章节检测 → 归档。
```

#### sanguo-ocr-text-3

- 三国演义连环画文字提取, 使用（2）方法，提取三国演义连环画文字失败，采用本地轻量级OCR提取方案成功。
- 提取扫描版连环画中的繁体中文文本，处理垂直从右向左的文本布局，并输出繁体和简体中文。
- 依赖 PaddleOCR 模型库（检测与识别模型）

#### yuan_kuocheng-5 (项目基于 GPT-SoVITS 框架 + AutoDL)

- 训练袁阔成评书风格的 AI 音色
- https://github.com/RVC-Boss/GPT-SoVITS: 开源 AI 语音克隆框架
- AutoDL -> .pth, .ckpt
- 支持在本地或云端下载权重后进行 TTS 推理，生成最终配音音频。


#### AI Companions (智能AI 伴侣)

- 伴侣创建与购买
- 流式聊天
- 记忆系统
- 语音交互: Kokoro, edge-tts
- 肖像生成
- 离线兜底引
- 身份验证与年龄门控
- 数据导出

#### AI 创业合伙人

- 信息发布：支持四类结构化帖子（找合伙人 / 我是人才 / 接项目 / 找资金），包含必填字段校验（技术栈、从业年限、合作模式、项目阶段等）。
- 隐私保护：联系方式需申请解锁（作者同意后才可见）；contactPrivate 字段在列表 API 中默认隐藏，除非触发解锁逻辑。
- 认证体系：支持“已认证”徽章展示，管理员可软隐藏垃圾帖。
- 社区互动, 搜索与筛选, 排序机制, AI 辅助,



#### nsfw-app (AIGC - NSFW)

- 本地生成：在本地 ComfyUI 实例上运行，支持多种风格（anime, realistic, hentai, hassaku），利用本地检查点（Checkpoints）和 LoRA。
- Cloudflare R2 存储桶

#### hairstyle (AIGC 发型生成器)

- collection发型裤, 用户照片已上传。
- safetensors/gguf? 人像特征保持 PhotoMaker-v1.bin, photon_v1.safetensors, FaceEmbedder
- comfyUI -> mp4
- 阿里云 OSS 和 Meitu 付费 API 

#### Whodunit (AIGC Game)

- 语音驱动的互动谋杀推理游戏，玩家通过声音（或打字）审问嫌疑人、收集证据并指控真凶。
- 动画风人物头像 (images/videos)
- 支持多角色智能配音（男/女角色独立音色、法官旁白等），提供动画风人物头像。
- 包含 6 个案件（3 个英文 +3 个中文），支持进度保存与成就系统。
- 提供 PWA 支持，可在手机浏览器中安装运行（Android 语音开箱即用，iOS 需打字或原生壳）。
- 案件数据为虚构（fake data），用于娱乐与推理体验。
- PWA, tablet support
- 阿里云 

####


#### 16x9-4: 图像尺寸的改变

- 多模态multimodal, SD, midjourney
- 剪映制作多媒体视频, Google Flow（https://labs.google/fx/tools/flow）制作短视频, 
- ModelArk, Volcengine, Seedance, 即梦 
- VideoGen
- MAGI-2


