(() => {
  const projects = [
    {n:'01',cat:'enterprise',color:'#087f78',light:'#d5e7dc',code:'DOCS → RAG',tag:{en:'ENTERPRISE AI',zh:'企业 AI'},title:{en:'Enterprise Document Intelligence',zh:'企业文档智能平台'},id:'ai-documents · AgenticOmni',summary:{en:'An ETL-to-RAG platform that turns business documents into a governed, searchable knowledge base.',zh:'以 ETL 到 RAG 流水线将多格式业务文档转化为可治理、可检索的知识库。'},detail:{en:'Document parsing, OCR, hybrid retrieval, multi-tenant controls, review queues, and workflow automation.',zh:'涵盖文档解析、OCR、混合检索、多租户隔离、人工审核与工作流自动化。'},stack:['Docling','PaddleOCR','RAG','FastAPI']},
    {n:'02',cat:'enterprise',color:'#e56848',light:'#f2dfd3',code:'PDF · XLS · IMG',tag:{en:'ENTERPRISE AI',zh:'企业 AI'},title:{en:'AI Invoice Processing',zh:'智能发票处理'},id:'ai-invoices · AgenticAP',summary:{en:'Extract structured invoice data across PDF, Excel, and image formats with validation and human review.',zh:'从 PDF、Excel 与图片发票中提取结构化字段，并加入验证和人工审核。'},detail:{en:'Self-correcting extraction, content-hash deduplication, and a planned path to GL coding, approvals, and ERP handoff.',zh:'包含自我修正提取、内容哈希去重；后续规划总账编码、审批与 ERP 交接。'},stack:['PaddleOCR','LlamaIndex','FastAPI','PostgreSQL']},
    {n:'03',cat:'enterprise',color:'#d8a91d',light:'#f1e6c7',code:'RAG + AGENTS',tag:{en:'ENTERPRISE AI',zh:'企业 AI'},title:{en:'AI Proposal Assistant',zh:'AI 投标助手'},id:'auto-bidder · AutoBidder',summary:{en:'Use knowledge retrieval and AI proposals to support bid qualification and business development.',zh:'结合知识检索与 AI 提案，辅助投标筛选和业务拓展。'},detail:{en:'Match opportunities to evidence, draft tailored proposals, and surface a fast go/no-go signal. Submission remains human-led.',zh:'将机会与知识证据匹配并生成定制提案，快速辅助投标判断；提交仍由人工负责。'},stack:['RAG','LLM agents','Python','KPI analytics']},
    {n:'04',cat:'multimodal',color:'#c3557e',light:'#f1dfe4',code:'IMAGE + STORY',tag:{en:'GENAI MEDIA',zh:'生成式媒体'},title:{en:'Traditional Chinese Comic Generator',zh:'传统白描连环画生成'},id:'lian-huan-ai',summary:{en:'Generate traditional line-art comic images paired with short historical story narration.',zh:'批量生成传统白描连环画，并配上简短历史故事解说。'},detail:{en:'A repeatable image and narration pipeline with local and hosted generation backends and Cloudflare R2 asset storage.',zh:'支持本地与托管图像生成后端，并将作品与元数据存入对象存储。'},stack:['ComfyUI','RunningHub','TTS','R2']},
    {n:'05',cat:'multimodal',color:'#7563ae',light:'#e5e0ef',code:'CLASSICAL TEXT → VIDEO',tag:{en:'GENAI MEDIA',zh:'生成式媒体'},title:{en:'Classical Chinese Story-to-Video',zh:'文言文故事转视频'},id:'wenyan2video',summary:{en:'Turn a classical Chinese story into a narrated, illustrated short video through a connected pipeline.',zh:'通过一体化流程将文言故事转化为配音与画面完整的短视频。'},detail:{en:'DeepSeek prepares scripts, Edge TTS generates narration, local ComfyUI creates scenes, and FFmpeg composes the final video.',zh:'DeepSeek 编写脚本、Edge TTS 合成配音、本地 ComfyUI 生成画面，最后由 FFmpeg 合成。'},stack:['DeepSeek','Edge TTS','ComfyUI','FFmpeg']},
    {n:'06',cat:'enterprise',color:'#4b75b5',light:'#dce5f0',code:'WEBSITE → GROUNDED ANSWER',tag:{en:'ENTERPRISE AI',zh:'企业 AI'},title:{en:'Website Knowledge Base for AI Chat',zh:'网站知识库 AI 助手'},id:'Site-ChatBot-Wiki',summary:{en:'Prepare website content as a focused knowledge base for grounded assistant answers.',zh:'将网站内容整理成聚焦知识库，为 AI 助手提供有据可循的回答。'},detail:{en:'Context assembly, intent detection, retrieval packaging, and guardrails for unknown questions and unsupported claims.',zh:'包含上下文聚合、意图识别、检索打包，以及对未知问题与无依据结论的护栏。'},stack:['RAG','Knowledge wiki','LLM guardrails']},
    {n:'07',cat:'models',color:'#7563ae',light:'#e7e1f1',code:'15 NOVELS · QLoRA',tag:{en:'MODEL & OCR',zh:'模型与 OCR'},title:{en:'Martial Arts Language Model Fine-tuning',zh:'武侠语言模型微调'},id:'jinyong-lora-1 · Qwen2.5-7B',summary:{en:'Fine-tune a Qwen model on a dataset based on 15 Jin Yong novels.',zh:'基于金庸 15 部武侠小说数据集，对 Qwen 模型进行 QLoRA 微调。'},detail:{en:'Train on an RTX 4090, merge the adapter, and export a GGUF model for local Ollama inference.',zh:'在 RTX 4090 上训练与合并 LoRA 权重，并导出 GGUF 供本地 Ollama 推理。'},stack:['Qwen2.5','QLoRA','GGUF','Ollama']},
    {n:'08',cat:'models',color:'#4b75b5',light:'#dce6f1',code:'PDF → OCR → ARCHIVE',tag:{en:'MODEL & OCR',zh:'模型与 OCR'},title:{en:'Martial Arts Comic PDF Extraction',zh:'武侠漫画 PDF 图文提取'},id:'wuxia-jiangyunxing-2',summary:{en:'Extract Chinese text and illustrations from scanned martial arts comic PDFs.',zh:'从扫描版武侠漫画 PDF 中提取中文文字与插图。'},detail:{en:'Split pages locally, process OCR on a remote GPU, then translate, detect chapters, and organize the results.',zh:'本地拆分页面、云端 GPU OCR，再进行翻译、章节识别与整理归档。'},stack:['PDF','RTX 4090','OCR','Python']},
    {n:'09',cat:'models',color:'#087f78',light:'#d5e7dc',code:'VERTICAL · RIGHT TO LEFT',tag:{en:'MODEL & OCR',zh:'模型与 OCR'},title:{en:'Three Kingdoms Comic OCR',zh:'三国连环画 OCR'},id:'sanguo-ocr-text-3',summary:{en:'Extract traditional Chinese from scanned comics with vertical, right-to-left text layout.',zh:'从扫描连环画中识别竖排、从右至左的繁体中文。'},detail:{en:'A focused local OCR workflow produces both traditional and simplified Chinese text.',zh:'通过本地轻量级 OCR 流程，输出繁体与简体中文文本。'},stack:['PaddleOCR','Traditional Chinese','OCR']},
    {n:'10',cat:'multimodal',color:'#c3557e',light:'#f1dfe4',code:'TEXT → VOICE',tag:{en:'GENAI MEDIA',zh:'生成式媒体'},title:{en:'Storytelling Voice Model',zh:'评书音色模型'},id:'yuan_kuocheng-5 · GPT-SoVITS',summary:{en:'Train and run a voice model experiment inspired by classic Chinese storytelling narration.',zh:'以经典评书讲述风格为灵感，训练并运行 AI 音色模型。'},detail:{en:'Train on cloud GPUs, download model weights, and generate narration locally or in the cloud.',zh:'在云端 GPU 训练模型，并可下载权重在本地或云端进行语音推理。'},stack:['GPT-SoVITS','TTS','AutoDL']},
    {n:'11',cat:'multimodal',color:'#e56848',light:'#f2dfd3',code:'CHAT · MEMORY · VOICE',tag:{en:'AI PRODUCTS',zh:'AI 产品'},title:{en:'AI Companions',zh:'AI 伴侣产品'},id:'Conversational product concept',summary:{en:'A character-based companion experience with conversational AI, memory, voice, and portraits.',zh:'融合对话式 AI、记忆、语音与肖像生成的角色伴侣体验。'},detail:{en:'Product workflow explores streaming chat, persistent memory, voice interaction, portrait creation, and data export.',zh:'探索流式聊天、长期记忆、语音互动、肖像创作与数据导出等产品流程。'},stack:['Streaming chat','Memory','Kokoro','Edge TTS']},
    {n:'12',cat:'enterprise',color:'#5c8066',light:'#dfe9dc',code:'PROFILE → INTRODUCTION',tag:{en:'ENTERPRISE AI',zh:'企业 AI'},title:{en:'AI Startup Co-founder Community',zh:'AI 创业合伙人社区'},id:'Structured collaboration platform',summary:{en:'A structured community for finding co-founders, talent, projects, and funding.',zh:'一个用于寻找创业伙伴、人才、项目与资金的结构化社区。'},detail:{en:'Profiles and posts support search, filtering, verification, moderation, and consent-based contact unlocks.',zh:'支持结构化资料、搜索筛选、认证审核，以及经同意后解锁联系方式。'},stack:['Search & filters','Privacy controls','AI assistance']},
    {n:'13',cat:'multimodal',color:'#7563ae',light:'#e5e0ef',code:'LOCAL ↔ HOSTED',tag:{en:'GENAI MEDIA',zh:'生成式媒体'},title:{en:'Image Generation Workflow',zh:'图像生成工作流'},id:'ComfyUI · hosted workflow routing',summary:{en:'Route image generation requests through local ComfyUI or a hosted workflow.',zh:'在本地图像生成环境与托管工作流之间灵活路由请求。'},detail:{en:'A single-user workflow combines local checkpoints and LoRAs with a hosted generation option.',zh:'单用户工作流整合本地模型、LoRA 与托管生成方案。'},stack:['ComfyUI','RunningHub','Model routing']},
    {n:'14',cat:'multimodal',color:'#087f78',light:'#d5e7dc',code:'PORTRAIT → STYLE → MOTION',tag:{en:'GENAI MEDIA',zh:'生成式媒体'},title:{en:'AI Hairstyle Preview',zh:'AI 发型预览'},id:'hairstyle · PhotoMaker workflow',summary:{en:'Preview generated hairstyle variations while working to preserve the person’s identity.',zh:'预览多种生成发型，同时尽量保持人物身份特征。'},detail:{en:'An image-to-video workflow combines identity-aware portrait conditioning, style generation, and motion output.',zh:'将身份特征保持、人像风格生成与视频动效连接为一条工作流。'},stack:['PhotoMaker','ComfyUI','Video','OSS']},
    {n:'15',cat:'multimodal',color:'#4b75b5',light:'#dce5f0',code:'6 FICTIONAL CASES',tag:{en:'GENAI MEDIA',zh:'生成式媒体'},title:{en:'Whodunit Voice Mystery Game',zh:'Whodunit 语音推理游戏'},id:'Whodunit · whodunit-voice',summary:{en:'A voice-driven mystery where players question suspects, gather clues, and make an accusation.',zh:'玩家通过语音审问嫌疑人、收集线索，并作出指认的互动推理游戏。'},detail:{en:'Six fictional cases, character voices, saved progress, achievements, and an installable PWA experience.',zh:'包含六个虚构案件、角色配音、进度保存、成就系统与可安装 PWA 体验。'},stack:['Voice interaction','PWA','Fictional cases']},
    {n:'16',cat:'multimodal',color:'#d8a91d',light:'#f1e6c7',code:'IMAGE · VIDEO · STORY',tag:{en:'EXPERIMENTS',zh:'实验项目'},title:{en:'Multimodal Image & Video Experiments',zh:'多模态图像与视频实验'},id:'16x9-4 · generative media studies',summary:{en:'Hands-on experiments in image editing, generative video, and short-form multimedia workflows.',zh:'探索图像编辑、生成式视频与短视频制作工作流。'},detail:{en:'Studies include Midjourney, Seedance, ModelArk, Google Flow, and editing workflows in Jianying.',zh:'尝试 Midjourney、Seedance、ModelArk、Google Flow 与剪映后期流程。'},stack:['Image generation','Video generation','Editing']}
  ];
  const grid = document.querySelector('#project-grid');
  const search = document.querySelector('#project-search');
  const empty = document.querySelector('#empty-state');
  const previews = {
    '01':['concepts/enterprise-document-intelligence.jpg'],
    '02':['concepts/ai-invoice-processing.jpg'],
    '03':['concepts/ai-proposal-assistant.jpg'],
    '04':['restyles/lianhuan-ai-panel-2.jpg'],
    '05':['lin-chong-snow.jpg','huangdi-mountain-journey.png'],
    '06':['concepts/website-knowledge-base.jpg'],
    '07':['concepts/wuxia-fine-tuning.jpg'],
    '08':['concepts/wuxia-comic-extraction.jpg'],
    '09':['concepts/three-kingdoms-ocr.jpg'],
    '10':['concepts/storytelling-voice-model.jpg','gongbi-genai-study.jpg'],
    '11':['restyles/ai-companions-commercial.jpg'],
    '12':['concepts/startup-community.jpg'],
    '13':['restyles/image-routing-cut-paper.jpg'],
    '14':['concepts/ai-hairstyle-preview.jpg'],
    '15':['restyles/whodunit-voice-anime.jpg'],
    '16':['restyles/multimodal-printmaking.jpg','huangdi-ascending-dragon-poster.jpg']
  };
  const filters = [...document.querySelectorAll('.filter')];
  const toggle = document.querySelector('.language-toggle');
  let activeFilter = 'all';
  let lang = 'en';
  try { lang = localStorage.getItem('wj-portfolio-language') || 'en'; } catch (_) {}
  const escapeHTML = (value) => String(value).replace(/[&<>"']/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
  const render = () => {
    const query = search.value.trim().toLowerCase();
    const visible = projects.filter(p => (activeFilter === 'all' || p.cat === activeFilter) && (!query || `${p.title.en} ${p.title.zh} ${p.id} ${p.summary.en} ${p.summary.zh} ${p.tag.en}`.toLowerCase().includes(query)));
    grid.innerHTML = visible.map(p => `<article class="project-card" style="--art-color:${p.color};--art-light:${p.light}"><div class="project-art${previews[p.n].length > 1 ? ' has-pair' : ''}">${previews[p.n].map(src=>`<img src="./assets/project-previews/${src}" alt="" loading="lazy" decoding="async" />`).join('')}<div class="art-tint" aria-hidden="true"></div><span class="art-code"><span data-en>Project preview</span><span data-zh>项目预览</span></span><span class="art-mark" aria-hidden="true">${p.n}</span><span class="art-word">${escapeHTML(p.id)}</span></div><div class="project-info"><p class="project-category">${escapeHTML(p.tag[lang])}</p><h3>${escapeHTML(p.title[lang])}</h3><p class="project-summary">${escapeHTML(p.summary[lang])}</p><div class="project-stack" aria-label="Technology tags">${p.stack.map(s=>`<span>${escapeHTML(s)}</span>`).join('')}</div><details class="project-detail"><summary><span data-en>Technical profile</span><span data-zh>技术介绍</span><span class="detail-arrow" aria-hidden="true">↗</span></summary><p>${escapeHTML(p.detail[lang])}</p></details></div></article>`).join('');
    empty.hidden = visible.length !== 0;
  };
  const setLanguage = (value) => {
    lang = value;
    document.body.dataset.lang = value;
    document.documentElement.lang = value;
    document.title = value === 'en' ? 'William Jiang — GenAI Solution Portfolio' : 'William Jiang — 生成式 AI 解决方案作品集';
    toggle.setAttribute('aria-label', value === 'en' ? 'Switch to Chinese' : '切换到英文');
    toggle.innerHTML = value === 'en' ? '中文 <span>↗</span>' : 'EN <span>↗</span>';
    search.placeholder = value === 'en' ? 'Find a project' : '搜索项目';
    search.setAttribute('aria-label', search.placeholder);
    try { localStorage.setItem('wj-portfolio-language', value); } catch (_) {}
    render();
  };
  filters.forEach(button => button.addEventListener('click', () => { activeFilter = button.dataset.filter; filters.forEach(item => item.classList.toggle('active', item === button)); render(); }));
  search.addEventListener('input', render);
  toggle.addEventListener('click', () => setLanguage(lang === 'en' ? 'zh' : 'en'));
  setLanguage(lang);
  const video = document.querySelector('.hero-media video');
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { video.pause(); video.removeAttribute('autoplay'); }
})();
