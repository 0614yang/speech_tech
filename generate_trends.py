import json, os, html as html_module, datetime

base_dir = r"C:\Users\chend\Documents\kimi\workspace\research\speech_tech"

# 读取趋势数据
with open(os.path.join(base_dir, 'trends_data.json'), 'r', encoding='utf-8') as f:
    data = json.load(f)

trends_data = data['trends']
papers = data['papers']

# 当前日期
today = datetime.date.today()
update_date = today.strftime("%Y年%m月%d日")
next_update = (today + datetime.timedelta(days=7)).strftime("%Y年%m月%d日")

# 定义每个趋势的发展阶段
stages_def = {
    "ssl": [
        {"name": "无监督预训练萌芽", "period": "2019-2020", "desc": "wav2vec, CPC等对比预测编码方法出现，探索无标注语音预训练", "milestones": [{"year": 2019, "text": "wav2vec: 自监督语音表示预训练"}, {"year": 2020, "text": "wav2vec 2.0: 对比学习+量化，少量标注微调即可SOTA"}]},
        {"name": "掩码预测范式确立", "period": "2021-2022", "desc": "受BERT启发，HuBERT、WavLM等掩码预测方法成为主流，离散单元预测提升表征质量", "milestones": [{"year": 2021, "text": "HuBERT: 掩码预测离散单元，语音BERT化"}, {"year": 2022, "text": "WavLM: 说话人无关表征，提升分离与识别性能"}]},
        {"name": "统一化与多模态", "period": "2022-2024", "desc": "data2vec统一模态预训练，多语言SSL扩展至100+语种，大规模无标注数据利用", "milestones": [{"year": 2022, "text": "data2vec: 统一语音/视觉/NLP自监督框架"}, {"year": 2023, "text": "wav2vec-BERT与多语言SSL模型扩展"}]},
        {"name": "LLM融合时代", "period": "2024-2026", "desc": "SSL编码器成为语音大模型基石，与LLM深度融合，端到端统一建模", "milestones": [{"year": 2024, "text": "SSL表征作为语音LLM编码器标准化"}, {"year": 2025, "text": "自监督与弱监督融合，多任务统一预训练"}, {"year": 2026, "text": "端侧SSL+LLM协同，高效语音理解"}]}
    ],
    "whisper": [
        {"name": "传统E2E ASR", "period": "2019-2021", "desc": "CTC、RNN-T、Attention-based Encoder-Decoder奠定基础，Conformer成为主流架构", "milestones": [{"year": 2020, "text": "Conformer: CNN+Transformer混合架构"}, {"year": 2021, "text": "RNN-T与AED在工业界大规模部署"}]},
        {"name": "大模型弱监督", "period": "2022-2023", "desc": "OpenAI Whisper以68万小时弱监督数据重新定义ASR，多语言多任务统一训练", "milestones": [{"year": 2022, "text": "Whisper发布: 68万小时多语言多任务ASR"}, {"year": 2023, "text": "Whisper在100+语种验证零-shot能力"}]},
        {"name": "高效化与蒸馏", "period": "2023-2024", "desc": "Distil-Whisper、Faster-Whisper等高效变体涌现，降低推理成本推动落地", "milestones": [{"year": 2023, "text": "Distil-Whisper: 知识蒸馏小型化"}, {"year": 2024, "text": "Faster-Whisper与量化优化方案"}]},
        {"name": "垂直领域应用", "period": "2024-2025", "desc": "Whisper微调成为医学转录、教育、法律等垂直领域标准方案，低资源语言适配", "milestones": [{"year": 2024, "text": "Whisper医学转录与临床ASR应用"}, {"year": 2025, "text": "方言与低资源语言Whisper微调标准化"}]},
        {"name": "可靠性与评测", "period": "2025-2026", "desc": "幻觉检测、长音频处理、Open ASR Leaderboard建立公平评测体系，推动工业级部署", "milestones": [{"year": 2025, "text": "Whisper幻觉检测与长音频分割研究"}, {"year": 2026, "text": "Open ASR Leaderboard: 多语言公平评测基准"}]}
    ],
    "speech_llm": [
        {"name": "音频编码器探索", "period": "2022-2023", "desc": "Qwen-Audio、SpeechGPT等探索将语音编码器接入LLM，初步实现跨模态理解", "milestones": [{"year": 2022, "text": "SpeechGPT: 语音+文本统一对话"}, {"year": 2023, "text": "Qwen-Audio: 音频理解多模态LLM"}]},
        {"name": "ASR与LLM拼接", "period": "2023-2024", "desc": "SLAM-ASR、LLM-based ASR框架成熟，LLM直接解码语音，Prompt工程优化", "milestones": [{"year": 2023, "text": "SLAM-ASR: 语音编码器+LLM解码器"}, {"year": 2024, "text": "LLM-based ASR: 端到端语音到文本理解"}]},
        {"name": "端到端统一", "period": "2024-2025", "desc": "Speech-LLM支持多轮对话、语音问答、情感理解，从识别走向理解", "milestones": [{"year": 2024, "text": "Speech-LLM: 统一语音理解与生成"}, {"year": 2025, "text": "多轮语音对话与实时交互LLM"}]},
        {"name": "实时流式", "period": "2025-2026", "desc": "流式Speech-LLM、实时语音Agent、低延迟语音交互成为工业焦点", "milestones": [{"year": 2025, "text": "流式语音LLM: 低延迟实时对话"}, {"year": 2026, "text": "语音Agent: 端到端语音交互系统"}]}
    ],
    "conformer": [
        {"name": "混合系统时代", "period": "2019-2020", "desc": "HMM-DNN混合系统向E2E过渡，CTC Loss解决对齐问题，但建模能力有限", "milestones": [{"year": 2019, "text": "CTC与Attention混合训练"}, {"year": 2020, "text": "Conformer: CNN+Transformer混合架构"}]},
        {"name": "Attention-E2E", "period": "2020-2021", "desc": "纯Transformer与Conformer成为主流，自注意力机制提升长程依赖建模", "milestones": [{"year": 2020, "text": "Conformer发布，ASR架构范式转移"}, {"year": 2021, "text": "Transformer Transducer统一流式与非流式"}]},
        {"name": "Transducer优化", "period": "2021-2022", "desc": "RNN-T与Conformer结合，联合CTC/Attention训练，流式推理优化首包延迟", "milestones": [{"year": 2021, "text": "Conformer-Transducer工业标准"}, {"year": 2022, "text": "联合训练与流式推理优化"}]},
        {"name": "效率革命", "period": "2023-2025", "desc": "FastConformer、模型量化剪枝、Spike Window Decoding等大幅降低计算量", "milestones": [{"year": 2023, "text": "FastConformer: 高效推理优化"}, {"year": 2024, "text": "Zipformer: 更快更好的编码器"}, {"year": 2025, "text": "Spike Window Decoding: 加速解码"}]},
        {"name": "后Transformer架构", "period": "2025-2026", "desc": "Mamba、BiMamba、Linear Attention等线性复杂度架构挑战Transformer，追求高效长序列建模", "milestones": [{"year": 2025, "text": "Mamba用于ASR: 线性复杂度探索"}, {"year": 2026, "text": "TC-BiMamba: 统一流式非流式"}]}
    ],
    "tts_diffusion": [
        {"name": "传统声码器", "period": "2019-2020", "desc": "WaveNet、HiFi-GAN、WaveGlow等神经声码器成为TTS标准后端，但声学模型与声码器分离", "milestones": [{"year": 2019, "text": "WaveGlow: 流式生成声码器"}, {"year": 2020, "text": "HiFi-GAN: 高效高保真声码器"}]},
        {"name": "E2E TTS", "period": "2020-2021", "desc": "VITS、FastSpeech、Tacotron等端到端模型消除声码器分离，实现文本直接到波形", "milestones": [{"year": 2020, "text": "VITS: 端到端TTS，变分推断+对抗训练"}, {"year": 2021, "text": "FastSpeech 2: 快速非自回归TTS"}]},
        {"name": "大模型语音合成", "period": "2022-2023", "desc": "VALL-E、Voicebox、Neural Codec LM等以大规模数据驱动零样本语音合成，神经编解码器成为新范式", "milestones": [{"year": 2022, "text": "VALL-E: 零样本语音合成，3秒提示克隆"}, {"year": 2023, "text": "Voicebox: 流式非自回归生成，多语言支持"}]},
        {"name": "零样本与风格控制", "period": "2023-2024", "desc": "声音克隆、情感控制、多语言无缝切换精细化，StyleTTS 2、DiSTAR等扩散模型提升表现力", "milestones": [{"year": 2023, "text": "StyleTTS 2: 扩散模型+对抗训练"}, {"year": 2024, "text": "DiSTAR: 扩散自回归表征TTS"}]},
        {"name": "实时对话级TTS", "period": "2024-2026", "desc": "流式生成、语音Agent集成、低延迟对话级TTS，支持实时交互与情感动态变化", "milestones": [{"year": 2024, "text": "实时TTS与对话系统结合"}, {"year": 2025, "text": "FlashLabs: 实时端到端语音Agent"}, {"year": 2026, "text": "对话级情感动态TTS"}]}
    ],
    "realtime": [
        {"name": "流式ASR基础", "period": "2020-2021", "desc": "因果卷积、流式RNN-T、Monotonic Attention等基础技术确保低延迟首包响应", "milestones": [{"year": 2020, "text": "因果卷积与流式Transformer"}, {"year": 2021, "text": "流式RNN-T与Monotonic Attention"}]},
        {"name": "端侧适配", "period": "2021-2022", "desc": "模型量化(INT8)、知识蒸馏、权重复用等技术将大模型压缩到移动端", "milestones": [{"year": 2021, "text": "量化感知训练与INT8推理"}, {"year": 2022, "text": "知识蒸馏小型化模型"}]},
        {"name": "专用轻量架构", "period": "2023-2024", "desc": "Moonshine、Tiny ASR、Edge专用模型从架构层面设计轻量高效，非简单压缩", "milestones": [{"year": 2023, "text": "Moonshine: 端侧专用ASR架构"}, {"year": 2024, "text": "Tiny ASR: 边缘设备高效推理"}]},
        {"name": "解码加速", "period": "2024-2025", "desc": "Spike Window Decoding、Zipformer、非自回归解码等从解码侧降低延迟", "milestones": [{"year": 2024, "text": "Zipformer: 更快更好的编码器"}, {"year": 2025, "text": "Spike Window: 加速解码技术"}]},
        {"name": "端侧LLM协同", "period": "2025-2026", "desc": "边缘Speech-LLM、端云协同推理、端侧小模型+云端大模型混合架构", "milestones": [{"year": 2025, "text": "端侧语音LLM部署探索"}, {"year": 2026, "text": "端云协同语音Agent"}]}
    ],
    "security": [
        {"name": "说话人验证", "period": "2019-2020", "desc": "x-vector、i-vector向ECAPA-TDNN演进，深度说话人嵌入成为验证标准", "milestones": [{"year": 2019, "text": "x-vector: 深度说话人嵌入"}, {"year": 2020, "text": "ECAPA-TDNN: 高效通道注意力验证"}]},
        {"name": "防伪检测起步", "period": "2020-2021", "desc": "ASVspoof竞赛推动语音防伪标准化，检测合成语音与重放攻击", "milestones": [{"year": 2020, "text": "ASVspoof 2019: 竞赛基准建立"}, {"year": 2021, "text": "ECAPA-TDNN用于防伪检测"}]},
        {"name": "深伪对抗", "period": "2022-2023", "desc": "TTS与Voice Cloning普及带来深伪风险，检测范围扩展到语音转换、部分伪造", "milestones": [{"year": 2022, "text": "语音转换与部分伪造检测"}, {"year": 2023, "text": "大规模深伪数据集构建"}]},
        {"name": "通用检测", "period": "2023-2024", "desc": "统一检测框架覆盖合成语音、语音转换、重放攻击、音频编辑等多种伪造类型", "milestones": [{"year": 2023, "text": "通用音频伪造检测框架"}, {"year": 2024, "text": "多类型伪造统一检测基准"}]},
        {"name": "生产级防御", "period": "2024-2026", "desc": "E2E-VGuard等工业级防御方案、语音水印、对抗训练、主动防御成为研究热点", "milestones": [{"year": 2024, "text": "E2E-VGuard: 生产级对抗防御"}, {"year": 2025, "text": "语音水印与溯源技术"}, {"year": 2026, "text": "主动防御与实时检测系统"}]}
    ],
    "multimodal": [
        {"name": "视听语音", "period": "2020-2021", "desc": "AVSpeech、LRS3等数据集推动视听ASR，唇读与面部信息辅助噪声环境语音识别", "milestones": [{"year": 2020, "text": "AVSpeech与LRS3数据集发布"}, {"year": 2021, "text": "视觉前端+Conformer后端视听ASR"}]},
        {"name": "视觉增强ASR", "period": "2022-2023", "desc": "Auto-AVSR实现自动标注视听数据，降低标注成本，视觉信息在静音场景发挥关键作用", "milestones": [{"year": 2022, "text": "视听数据自动标注探索"}, {"year": 2023, "text": "Auto-AVSR: 自动标注+视听训练"}]},
        {"name": "多模态大模型", "period": "2023-2024", "desc": "VAPO、音视文统一理解，多模态大模型实现视频、音频、文本统一处理", "milestones": [{"year": 2023, "text": "VAPO: 幻灯片+语音联合识别"}, {"year": 2024, "text": "Omni-modal LLM: 音视文统一"}]},
        {"name": "Omni-modal Agent", "period": "2024-2026", "desc": "多模态Agent实现音视频统一理解、视频语音问答、实时视觉辅助语音交互", "milestones": [{"year": 2024, "text": "多模态语音Agent原型"}, {"year": 2025, "text": "视频语音问答系统"}, {"year": 2026, "text": "实时音视交互Agent"}]}
    ],
    "low_resource": [
        {"name": "数据稀缺挑战", "period": "2019-2020", "desc": "小语种ASR面临数据稀缺，依赖数据增强、多任务学习、跨语言迁移等技巧", "milestones": [{"year": 2019, "text": "小语种数据增强与多任务学习"}, {"year": 2020, "text": "Common Voice扩展至50+语种"}]},
        {"name": "多语言迁移", "period": "2020-2021", "desc": "wav2vec多语言预训练、多语言模型共享音素空间，跨语言迁移学习成为主流", "milestones": [{"year": 2020, "text": "wav2vec多语言预训练"}, {"year": 2021, "text": "多语言模型共享音素空间"}]},
        {"name": "Whisper零样本", "period": "2022-2023", "desc": "Whisper在99种语言上验证零样本能力，代码切换(CS)ASR研究兴起，无需目标语言标注", "milestones": [{"year": 2022, "text": "Whisper 99语言零-shot ASR"}, {"year": 2023, "text": "代码切换ASR研究热潮"}]},
        {"name": "大规模扩展", "period": "2023-2024", "desc": "1000+语言覆盖、Open ASR Leaderboard公平评测、多语言基准测试标准化", "milestones": [{"year": 2023, "text": "Scaling to 1000+ Languages"}, {"year": 2024, "text": "Open ASR Leaderboard: 公平评测"}]},
        {"name": "全语言覆盖", "period": "2024-2026", "desc": "1600+语言开源ASR、方言保护、跨语言迁移到未见过语言对，实现真正多语言", "milestones": [{"year": 2024, "text": "Omnilingual ASR: 1600+语言"}, {"year": 2025, "text": "方言与濒危语言保护"}, {"year": 2026, "text": "未见过语言对泛化"}]}
    ],
    "separation": [
        {"name": "传统信号处理", "period": "2019-2020", "desc": "时频掩码、Beamforming、ICA等传统方法，深度学习方法开始涌现", "milestones": [{"year": 2019, "text": "深度聚类与时频掩码"}, {"year": 2020, "text": "深度学习+传统信号处理混合"}]},
        {"name": "深度分离网络", "period": "2020-2021", "desc": "Conv-TasNet纯时域分离、DPRNN双路径循环网络，端到端分离超越传统方法", "milestones": [{"year": 2020, "text": "Conv-TasNet: 纯时域分离"}, {"year": 2021, "text": "DPRNN: 双路径循环网络"}]},
        {"name": "Transformer分离", "period": "2021-2023", "desc": "SepFormer、DPTNet引入Transformer进行分离建模，自注意力捕获长程依赖", "milestones": [{"year": 2021, "text": "SepFormer: Transformer分离"}, {"year": 2022, "text": "DPTNet: 双路径Transformer"}, {"year": 2023, "text": "分离+ASR联合优化"}]},
        {"name": "任务耦合", "period": "2023-2024", "desc": "语音分离与ASR联合训练、目标说话人提取(TSE)、语音增强与识别一体化", "milestones": [{"year": 2023, "text": "联合训练: 分离+ASR"}, {"year": 2024, "text": "目标说话人提取优化"}]},
        {"name": "新架构与生成式", "period": "2024-2026", "desc": "Mamba架构用于分离、Diffusion生成式分离、语言查询分离(Language-Queried)等前沿探索", "milestones": [{"year": 2024, "text": "Mamba用于语音分离"}, {"year": 2025, "text": "Diffusion生成式分离"}, {"year": 2026, "text": "语言查询分离与自然语言控制"}]}
    ]
}

# 标记新文献（2025-2026年）
NEW_YEAR_THRESHOLD = 2025
for p in papers:
    p['is_new'] = p.get('year', 0) >= NEW_YEAR_THRESHOLD

new_count = sum(1 for p in papers if p['is_new'])

# 统计
year_min = min(p['year'] for p in papers if p['year'] > 0)
year_max = max(p['year'] for p in papers if p['year'] > 0)
total = len(papers)

# 为每个趋势添加发展阶段和统计
for t in trends_data:
    t['representative'] = sorted([p for p in t['papers'] if p['year'] > 0], key=lambda x: x['year'], reverse=True)[:20]
    t['stages'] = stages_def.get(t['id'], [])
    t['new_count'] = sum(1 for p in t['papers'] if p.get('is_new', False))

# 构建全局时间线
global_timeline = []
for t in trends_data:
    for m in t['milestones']:
        global_timeline.append({'year': m['year'], 'text': m['text'], 'trend': t['name'], 'color': t['color']})
global_timeline = sorted(global_timeline, key=lambda x: (x['year'], x['text']))

papers_json = json.dumps(papers, ensure_ascii=False)
trends_json = json.dumps([{
    'id': t['id'], 'name': t['name'], 'en_name': t['en_name'],
    'description': t['description'], 'color': t['color'],
    'count': t['count'], 'new_count': t['new_count'],
    'milestones': t['milestones'], 'stages': t.get('stages', [])
} for t in trends_data], ensure_ascii=False)

# HTML生成
parts = []
parts.append('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>SpeechTech Trends | 语音技术趋势洞察</title><style>')
parts.append('''
:root{--primary:#667eea;--secondary:#764ba2;--bg:#f8fafc;--card:#ffffff;--text:#1e293b;--text-light:#64748b;--border:#e2e8f0;--shadow:0 4px 20px rgba(0,0,0,0.08);--radius:16px;--new:#ff6b6b;--new-bg:#fff0f0;}
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--text);line-height:1.6;}
.header{background:linear-gradient(135deg,#667eea 0%,#764ba2 50%,#f093fb 100%);color:white;padding:50px 20px 90px;text-align:center;position:relative;overflow:hidden;}
.header::before{content:'';position:absolute;top:-50%;left:-50%;width:200%;height:200%;background:radial-gradient(circle,rgba(255,255,255,0.1) 1px,transparent 1px);background-size:30px 30px;animation:move 20s linear infinite;}
@keyframes move{0%{transform:translate(0,0);}100%{transform:translate(30px,30px);}}
.header h1{font-size:3em;font-weight:800;margin-bottom:12px;position:relative;text-shadow:0 2px 10px rgba(0,0,0,0.2);}
.header p{font-size:1.2em;opacity:0.9;position:relative;}
.update-badge{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,0.2);padding:8px 20px;border-radius:30px;margin-top:16px;font-size:0.95em;backdrop-filter:blur(10px);}
.update-badge .dot{width:8px;height:8px;border-radius:50%;background:#4cd964;animation:pulse 2s infinite;}
@keyframes pulse{0%{opacity:1;}50%{opacity:0.5;}100%{opacity:1;}}
.container{max-width:1400px;margin:0 auto;padding:0 20px;}
.stats-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:20px;margin-top:-50px;position:relative;z-index:10;margin-bottom:40px;}
.stat-card{background:var(--card);border-radius:var(--radius);padding:28px;text-align:center;box-shadow:var(--shadow);transition:transform 0.3s;}
.stat-card:hover{transform:translateY(-4px);}
.stat-card .num{font-size:2.4em;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.stat-card .label{color:var(--text-light);font-size:0.95em;margin-top:4px;}
.stat-card .new-tag{color:var(--new);font-size:0.85em;font-weight:600;margin-top:4px;}

.timeline-section{margin:50px 0;}
.timeline-section h2{text-align:center;font-size:1.8em;margin-bottom:30px;color:var(--text);}
.timeline{position:relative;padding:20px 0;overflow-x:auto;}
.timeline-track{display:flex;gap:0;min-width:max-content;position:relative;padding:40px 20px;}
.timeline-track::before{content:'';position:absolute;top:68px;left:0;right:0;height:4px;background:linear-gradient(90deg,var(--primary),var(--secondary));border-radius:2px;}
.timeline-item{flex:0 0 220px;padding:0 15px;position:relative;text-align:center;}
.timeline-dot{width:16px;height:16px;border-radius:50%;background:var(--card);border:4px solid;margin:0 auto 12px;position:relative;z-index:2;}
.timeline-year{font-size:1.3em;font-weight:700;margin-bottom:6px;}
.timeline-text{font-size:0.85em;color:var(--text-light);line-height:1.5;}

.trends-section{margin:50px 0;}
.trends-section h2{text-align:center;font-size:1.8em;margin-bottom:10px;}
.trends-section .subtitle{text-align:center;color:var(--text-light);margin-bottom:30px;}
.trend-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(400px,1fr));gap:24px;}
.trend-card{background:var(--card);border-radius:var(--radius);padding:28px;box-shadow:var(--shadow);cursor:pointer;transition:all 0.3s;border-left:5px solid;position:relative;overflow:hidden;}
.trend-card:hover{transform:translateY(-6px);box-shadow:0 12px 40px rgba(0,0,0,0.12);}
.trend-card .trend-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:12px;}
.trend-card .trend-name{font-size:1.25em;font-weight:700;}
.trend-card .trend-en{font-size:0.8em;color:var(--text-light);margin-top:2px;}
.trend-card .trend-count{background:var(--bg);padding:4px 12px;border-radius:20px;font-size:0.85em;font-weight:600;}
.trend-card .new-count{background:var(--new-bg);color:var(--new);padding:4px 10px;border-radius:20px;font-size:0.8em;font-weight:600;margin-left:6px;}
.trend-card .trend-desc{color:var(--text-light);font-size:0.9em;line-height:1.6;margin-bottom:16px;}
.trend-card .milestones{margin-bottom:12px;}
.trend-card .milestone{display:flex;align-items:baseline;gap:8px;font-size:0.85em;margin-bottom:6px;}
.trend-card .milestone-year{font-weight:700;min-width:40px;}
.trend-card .milestone-text{color:var(--text-light);}
.trend-card .expand-hint{text-align:center;color:var(--primary);font-size:0.85em;margin-top:10px;}

/* 发展阶段时间线 */
.stage-track{position:relative;padding:20px 0;margin-top:15px;}
.stage-track::before{content:'';position:absolute;top:28px;left:0;right:0;height:3px;background:var(--border);border-radius:2px;}
.stage-list{display:flex;gap:10px;overflow-x:auto;padding-bottom:10px;}
.stage-item{flex:0 0 160px;text-align:center;position:relative;cursor:pointer;}
.stage-item .stage-dot{width:14px;height:14px;border-radius:50%;background:var(--card);border:3px solid var(--border);margin:0 auto 8px;position:relative;z-index:2;transition:all 0.3s;}
.stage-item:hover .stage-dot{border-color:var(--primary);transform:scale(1.2);}
.stage-item.active .stage-dot{border-color:var(--primary);background:var(--primary);}
.stage-item .stage-name{font-size:0.8em;font-weight:600;margin-bottom:4px;}
.stage-item .stage-period{font-size:0.7em;color:var(--text-light);}
.stage-detail{display:none;margin-top:15px;padding:15px;background:var(--bg);border-radius:10px;}
.stage-detail.active{display:block;animation:fadeIn 0.3s ease;}
.stage-detail p{font-size:0.85em;color:var(--text-light);margin-bottom:10px;}
.stage-detail .stage-milestones{font-size:0.8em;}
.stage-detail .stage-milestones li{margin-bottom:4px;}

.trend-detail{display:none;margin-top:20px;padding-top:20px;border-top:1px solid var(--border);}
.trend-detail.active{display:block;animation:fadeIn 0.3s ease;}
@keyframes fadeIn{from{opacity:0;transform:translateY(-10px);}to{opacity:1;transform:translateY(0);}}
.trend-detail h4{margin-bottom:12px;font-size:1em;}
.paper-list{max-height:400px;overflow-y:auto;}
.paper-item{display:flex;align-items:center;gap:12px;padding:10px 0;border-bottom:1px solid var(--border);}
.paper-item:last-child{border-bottom:none;}
.paper-item .p-year{min-width:42px;font-weight:700;font-size:0.85em;color:var(--text-light);}
.paper-item .p-title{flex:1;font-size:0.9em;}
.paper-item .p-new{background:var(--new);color:white;padding:2px 6px;border-radius:4px;font-size:0.7em;font-weight:600;margin-left:6px;}
.paper-item .p-link{font-size:0.8em;}
.paper-item .p-link a{color:var(--primary);text-decoration:none;}
.paper-item .p-link a:hover{text-decoration:underline;}
.paper-item.new-paper{background:var(--new-bg);margin:0 -10px;padding:10px;border-radius:8px;}

.library-section{margin:50px 0;background:var(--card);border-radius:var(--radius);padding:30px;box-shadow:var(--shadow);}
.library-section h2{text-align:center;margin-bottom:20px;}
.search-box{display:flex;gap:12px;margin-bottom:20px;flex-wrap:wrap;}
.search-box input{flex:1;min-width:200px;padding:12px 16px;border:2px solid var(--border);border-radius:10px;font-size:15px;outline:none;}
.search-box input:focus{border-color:var(--primary);}
.search-box select{padding:12px 16px;border:2px solid var(--border);border-radius:10px;font-size:15px;background:white;}
.result-count{color:var(--text-light);font-size:0.9em;margin-bottom:12px;}
.lib-table{width:100%;border-collapse:collapse;font-size:14px;}
.lib-table th{background:var(--bg);padding:12px;text-align:left;font-weight:600;color:var(--text-light);position:sticky;top:0;}
.lib-table td{padding:12px;border-bottom:1px solid var(--border);vertical-align:top;}
.lib-table tr:hover{background:var(--bg);}
.lib-table tr.new-row{background:var(--new-bg);}
.lib-table tr.new-row:hover{background:#ffe0e0;}
.lib-table .lib-title{max-width:350px;}
.lib-table .lib-tech{font-size:12px;color:var(--text-light);}
.tech-tag{display:inline-block;background:#e0e7ff;color:var(--primary);padding:2px 8px;border-radius:4px;font-size:11px;margin:2px;}
.new-tag-small{display:inline-block;background:var(--new);color:white;padding:1px 5px;border-radius:3px;font-size:10px;margin-left:4px;vertical-align:middle;}
.btn{display:inline-block;padding:5px 12px;background:var(--primary);color:white;text-decoration:none;border-radius:6px;font-size:12px;}
.btn:hover{background:var(--secondary);}
.footer{text-align:center;padding:40px 20px;color:var(--text-light);font-size:0.9em;border-top:1px solid var(--border);margin-top:40px;}
.footer a{color:var(--primary);text-decoration:none;}

@media(max-width:768px){.header h1{font-size:2em;}.trend-grid{grid-template-columns:1fr;}.timeline-track{padding:20px 10px;}.timeline-item{flex:0 0 180px;}}
''')
parts.append('</style></head><body>')

# Header with update info
parts.append(f'<div class="header"><h1>SpeechTech Trends</h1><p>语音技术趋势洞察 · {total}篇文献 · {year_min}-{year_max} · 10大核心技术趋势</p><div class="update-badge"><div class="dot"></div><span>最后更新：{update_date} · 每周日自动更新 · 下次更新：{next_update}</span></div></div>')

parts.append('<div class="container">')

# Stats
parts.append('<div class="stats-row">')
parts.append(f'<div class="stat-card"><div class="num">{total}</div><div class="label">收录文献</div></div>')
parts.append(f'<div class="stat-card"><div class="num">10</div><div class="label">技术趋势</div></div>')
parts.append(f'<div class="stat-card"><div class="num">5</div><div class="label">研究领域</div></div>')
parts.append(f'<div class="stat-card"><div class="num">{new_count}</div><div class="label">本周新增</div><div class="new-tag">{year_max}年最新文献</div></div>')
parts.append('</div>')

# Global Timeline
parts.append('<div class="timeline-section"><h2>语音技术演进时间轴</h2><div class="timeline"><div class="timeline-track">')
seen = set()
for item in global_timeline:
    key = (item['year'], item['text'])
    if key not in seen:
        seen.add(key)
        c = html_module.escape(item['color'])
        y = item['year']
        txt = html_module.escape(item['text'])
        parts.append(f'<div class="timeline-item"><div class="timeline-dot" style="border-color:{c}"></div><div class="timeline-year" style="color:{c}">{y}</div><div class="timeline-text">{txt}</div></div>')
parts.append('</div></div></div>')

# Trend cards with stages
parts.append('<div class="trends-section"><h2>十大核心技术趋势</h2><p class="subtitle">点击卡片展开发展阶段与代表文献 · 🔴 红色标记为2025+年最新文献</p><div class="trend-grid" id="trendGrid">')

for t in trends_data:
    tc = html_module.escape(t['color'])
    name = html_module.escape(t['name'])
    en = html_module.escape(t['en_name'])
    desc = html_module.escape(t['description'])
    count = t['count']
    new_c = t['new_count']
    tid = t['id']
    
    ms_html = ''.join([
        f'<div class="milestone"><span class="milestone-year" style="color:{tc}">{m["year"]}</span><span class="milestone-text">{html_module.escape(m["text"])}</span></div>'
        for m in t['milestones'][:4]
    ])
    
    # Stages
    stages_html = ''
    if t.get('stages'):
        stages_html += '<div class="stage-track"><div class="stage-list">'
        for i, s in enumerate(t['stages']):
            active = ' active' if i == 0 else ''
            stages_html += f'<div class="stage-item{active}" onclick="showStage(this, \'{tid}\', {i})"><div class="stage-dot" style="border-color:{tc}"></div><div class="stage-name">{html_module.escape(s["name"])}</div><div class="stage-period">{html_module.escape(s["period"])}</div></div>'
        stages_html += '</div>'
        for i, s in enumerate(t['stages']):
            active = ' active' if i == 0 else ''
            sm = ''.join([f'<li><strong>{m["year"]}</strong> {html_module.escape(m["text"])}</li>' for m in s.get('milestones', [])])
            stages_html += f'<div class="stage-detail{active}" id="stage-{tid}-{i}"><p>{html_module.escape(s["desc"])}</p><ul class="stage-milestones">{sm}</ul></div>'
        stages_html += '</div>'
    
    papers_html = ''
    for p in t['representative']:
        title_short = html_module.escape(p['title'][:75] + ('...' if len(p['title']) > 75 else ''))
        new_badge = '<span class="p-new">NEW</span>' if p.get('is_new', False) else ''
        new_cls = ' new-paper' if p.get('is_new', False) else ''
        papers_html += f'<div class="paper-item{new_cls}"><span class="p-year">{p["year"]}</span><span class="p-title">{title_short}{new_badge}</span><span class="p-link"><a href="https://arxiv.org/pdf/{p["arxiv_id"]}" target="_blank">PDF</a> · <a href="https://arxiv.org/abs/{p["arxiv_id"]}" target="_blank">摘要</a></span></div>'
    
    parts.append(f'<div class="trend-card" style="border-left-color:{tc}" onclick="toggleTrend(this,\'{tid}\')">')
    parts.append(f'<div class="trend-header"><div><div class="trend-name">{name}</div><div class="trend-en">{en}</div></div><div><span class="trend-count" style="color:{tc}">{count} 篇</span><span class="new-count">{new_c} 新</span></div></div>')
    parts.append(f'<div class="trend-desc">{desc}</div><div class="milestones">{ms_html}</div>{stages_html}')
    parts.append(f'<div class="expand-hint">▼ 点击查看代表文献</div>')
    parts.append(f'<div class="trend-detail" id="detail-{tid}"><h4>📚 代表文献（按年份倒序 · 🔴 最新文献）</h4><div class="paper-list">{papers_html}</div></div></div>')

parts.append('</div></div>')

# Library search
parts.append('<div class="library-section"><h2>🔍 完整文献库</h2><div class="search-box">')
parts.append('<input type="text" id="libSearch" placeholder="搜索标题、作者、技术关键词..." oninput="searchLib()">')
parts.append('<select id="libTrend" onchange="searchLib()"><option value="">全部趋势</option>')
for t in trends_data:
    parts.append(f'<option value="{t["id"]}">{html_module.escape(t["name"])}</option>')
parts.append('</select><select id="libYear" onchange="searchLib()"><option value="">全部年份</option>')
for y in range(year_max, year_min - 1, -1):
    parts.append(f'<option value="{y}">{y}</option>')
parts.append('</select><select id="libNew" onchange="searchLib()"><option value="">全部文献</option><option value="1">仅看最新(2025+)</option></select></div>')
parts.append('<div class="result-count" id="resultCount"></div>')
parts.append('<div style="overflow-x:auto;"><table class="lib-table" id="libTable"><thead><tr><th>arXiv ID</th><th>标题</th><th>年份</th><th>技术分类</th><th>操作</th></tr></thead><tbody id="libTbody"></tbody></table></div></div>')

parts.append('</div>')

parts.append(f'<div class="footer"><p>📚 本网站仅提供论文索引与导航服务，所有 PDF 文件版权归作者及出版方所有</p><p>PDF 下载链接指向 <a href="https://arxiv.org" target="_blank">arXiv.org</a> 官方服务器 · 最后更新：{update_date} · 每周日自动更新</p><p style="margin-top:10px;">SpeechTech Trends · 语音技术趋势洞察 · 510篇文献分类库</p></div>')

# JavaScript
parts.append(f'<script>')
parts.append(f'const allPapers = {papers_json};')
parts.append(f'const allTrends = {trends_json};')
parts.append('''
function showStage(el, tid, idx) {
  document.querySelectorAll('#stage-' + tid + ' + .stage-list .stage-item, .stage-list .stage-item').forEach(function(item) {
    if (item.closest('.trend-card').querySelector('.trend-detail').id === 'detail-' + tid) {
      item.closest('.trend-card').querySelectorAll('.stage-item').forEach(si => si.classList.remove('active'));
    }
  });
  var card = el.closest('.trend-card');
  card.querySelectorAll('.stage-item').forEach(si => si.classList.remove('active'));
  el.classList.add('active');
  card.querySelectorAll('.stage-detail').forEach(d => d.classList.remove('active'));
  var target = card.querySelector('#stage-' + tid + '-' + idx);
  if (target) target.classList.add('active');
}
function toggleTrend(card, tid) {
  const detail = card.querySelector('.trend-detail');
  const hint = card.querySelector('.expand-hint');
  const isActive = detail.classList.contains('active');
  document.querySelectorAll('.trend-detail.active').forEach(d => d.classList.remove('active'));
  document.querySelectorAll('.expand-hint').forEach(h => h.textContent = '▼ 点击查看代表文献');
  if (!isActive) { detail.classList.add('active'); hint.textContent = '▲ 收起文献列表'; }
}
function searchLib() {
  const q = document.getElementById('libSearch').value.toLowerCase();
  const trend = document.getElementById('libTrend').value;
  const year = document.getElementById('libYear').value;
  const onlyNew = document.getElementById('libNew').value === '1';
  const tbody = document.getElementById('libTbody');
  let filtered = allPapers.filter(p => {
    const matchQ = !q || p.title.toLowerCase().includes(q) || (p.authors && p.authors.toLowerCase().includes(q)) || (p.key_tech && p.key_tech.toLowerCase().includes(q));
    const matchTrend = !trend || (p.trend_ids && p.trend_ids.includes(trend));
    const matchYear = !year || String(p.year) === year;
    const matchNew = !onlyNew || p.is_new;
    return matchQ && matchTrend && matchYear && matchNew;
  });
  document.getElementById('resultCount').textContent = '共找到 ' + filtered.length + ' 篇文献' + (onlyNew ? ' (仅最新2025+)' : '');
  tbody.innerHTML = filtered.slice(0, 50).map(p => {
    const title = p.title.length > 60 ? p.title.substring(0, 60) + '...' : p.title;
    let techTags = '';
    if (p.key_tech && p.key_tech !== 'General') {
      const parts = p.key_tech.split(';');
      techTags = parts.slice(0, 2).map(part => { const cat = part.split(':')[0].trim(); return '<span class="tech-tag">' + cat + '</span>'; }).join('');
    }
    const newBadge = p.is_new ? '<span class="new-tag-small">NEW</span>' : '';
    const newRow = p.is_new ? 'new-row' : '';
    return '<tr class="' + newRow + '"><td><a href="https://arxiv.org/abs/' + p.arxiv_id + '" target="_blank" style="color:#667eea;text-decoration:none;font-family:monospace;">' + p.arxiv_id + '</a></td><td class="lib-title">' + title + newBadge + '</td><td>' + (p.year || '-') + '</td><td class="lib-tech">' + techTags + '</td><td><a href="https://arxiv.org/pdf/' + p.arxiv_id + '" class="btn" target="_blank">PDF</a></td></tr>';
  }).join('');
  if (filtered.length === 0) tbody.innerHTML = '<tr><td colspan="5" style="text-align:center;padding:40px;color:#888;">未找到匹配文献</td></tr>';
}
searchLib();
''')
parts.append('</script></body></html>')

output_path = os.path.join(base_dir, 'deploy', 'trends.html')
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(''.join(parts))

size = os.path.getsize(output_path)
print(f"trends.html generated: {output_path}")
print(f"Size: {size/1024:.1f} KB")
print(f"Papers: {total}, New (2025+): {new_count}, Date: {update_date}")
