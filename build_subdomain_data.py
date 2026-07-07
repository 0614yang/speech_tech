import csv, os, json, html as html_module, datetime

base_dir = r"C:\Users\chend\Documents\kimi\workspace\research\speech_tech"

# 读取所有论文数据
all_papers = {}
for sd in ['speech_recognition', 'speech_synthesis', 'speaker_recognition', 'sound_classification', 'sound_separation']:
    csv_path = os.path.join(base_dir, f'{sd}_catalog.csv')
    papers = []
    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                year = int(row['year']) if row['year'] else 0
            except:
                year = 0
            papers.append({
                'arxiv_id': row['arxiv_id'],
                'title': row['title'].strip(),
                'year': year,
                'authors': row.get('authors', ''),
                'key_tech': row.get('key_tech', 'General'),
                'subdomain': sd,
                'is_new': year >= 2025
            })
    all_papers[sd] = papers

# 5个子领域的技术分支定义
subdomain_branches = {
    'speech_recognition': {
        'name': '语音识别 (ASR)',
        'color': '#667eea',
        'branches': [
            {
                'id': 'asr_arch',
                'name': '端到端架构演进',
                'desc': '从混合HMM系统到纯神经网络端到端架构，CTC、Attention、RNN-T、Conformer到Mamba的范式转移',
                'timeline': [
                    {'year': 2019, 'title': 'CTC与Attention混合训练', 'desc': 'CTC解决对齐问题，Attention提升建模能力，联合训练成为主流', 'keywords': ['ctc', 'attention', 'encoder-decoder']},
                    {'year': 2020, 'title': 'Conformer架构发布', 'desc': 'CNN局部特征+Transformer全局建模，Conformer成为ASR标准架构', 'keywords': ['conformer']},
                    {'year': 2021, 'title': 'RNN-T/Transducer工业落地', 'desc': 'Conformer-Transducer成为流式ASR工业标准，支持实时推理', 'keywords': ['transducer', 'rnnt', 'rnn-t']},
                    {'year': 2023, 'title': 'FastConformer与效率优化', 'desc': 'FastConformer、E-Branchformer等优化推理速度，降低计算成本', 'keywords': ['fastconformer', 'efficient', 'lightweight']},
                    {'year': 2025, 'title': 'Mamba线性复杂度架构', 'desc': 'TC-BiMamba、Decoder-only Conformer探索线性复杂度，挑战Transformer二次复杂度', 'keywords': ['mamba', 'bimamba']},
                    {'year': 2026, 'title': '下一代架构融合', 'desc': 'Linear Attention、RWKV、Mamba与Conformer融合，追求高效长序列建模', 'keywords': ['mamba', 'linear attention']}
                ]
            },
            {
                'id': 'asr_ssl',
                'name': '自监督预训练',
                'desc': '从无标注语音数据学习通用表示，wav2vec、HuBERT、WavLM大幅降低标注依赖',
                'timeline': [
                    {'year': 2019, 'title': 'wav2vec对比预测编码', 'desc': 'Facebook提出wav2vec，通过对比学习从无标注语音预训练', 'keywords': ['wav2vec']},
                    {'year': 2020, 'title': 'wav2vec 2.0量化微调', 'desc': 'wav2vec 2.0引入量化模块，少量标注微调即可达到SOTA', 'keywords': ['wav2vec']},
                    {'year': 2021, 'title': 'HuBERT掩码预测范式', 'desc': '受BERT启发，HuBERT用掩码预测离散单元，语音BERT化', 'keywords': ['hubert']},
                    {'year': 2022, 'title': 'WavLM说话人无关表征', 'desc': 'WavLM引入说话人无关目标，提升分离、识别、验证多任务性能', 'keywords': ['wavlm']},
                    {'year': 2023, 'title': '多语言SSL扩展', 'desc': 'wav2vec-BERT、XLS-R等扩展至100+语种，多语言统一预训练', 'keywords': ['wav2vec', 'multilingual']},
                    {'year': 2025, 'title': 'SSL与LLM深度融合', 'desc': 'SSL编码器成为语音大模型标准前端，与LLM端到端联合训练', 'keywords': ['wav2vec', 'llm']}
                ]
            },
            {
                'id': 'asr_whisper',
                'name': '大模型弱监督ASR',
                'desc': 'OpenAI Whisper以68万小时弱监督数据重新定义ASR，多语言多任务统一',
                'timeline': [
                    {'year': 2022, 'title': 'Whisper发布', 'desc': 'OpenAI发布Whisper，68万小时多语言多任务ASR，零样本跨语言迁移', 'keywords': ['whisper']},
                    {'year': 2023, 'title': '高效变体涌现', 'desc': 'Distil-Whisper、Faster-Whisper、Whisper-Fine-tuning等降低推理成本', 'keywords': ['whisper', 'distill']},
                    {'year': 2024, 'title': '垂直领域应用', 'desc': 'Whisper微调成为医学转录、教育、法律等垂直领域标准方案', 'keywords': ['whisper', 'medical', 'clinical']},
                    {'year': 2025, 'title': '可靠性与评测', 'desc': 'Whisper幻觉检测、长音频处理、Open ASR Leaderboard公平评测', 'keywords': ['whisper', 'hallucination']},
                    {'year': 2026, 'title': '下一代Whisper模型', 'desc': '更大规模、更强鲁棒性、多模态融合的Whisper继任者研究', 'keywords': ['whisper']}
                ]
            },
            {
                'id': 'asr_efficiency',
                'name': '效率与实时优化',
                'desc': '从模型量化、知识蒸馏到专用架构设计，推动ASR从云端到边缘设备',
                'timeline': [
                    {'year': 2020, 'title': '流式推理基础', 'desc': '因果卷积、Monotonic Attention、流式RNN-T确保低延迟首包响应', 'keywords': ['streaming', 'real-time', 'causal']},
                    {'year': 2021, 'title': '量化与蒸馏', 'desc': 'INT8量化、知识蒸馏将大模型压缩到移动端，量化感知训练', 'keywords': ['quantization', 'distill', 'int8']},
                    {'year': 2023, 'title': '专用轻量架构', 'desc': 'Moonshine、TinyASR、Edge专用模型从架构层面设计轻量高效', 'keywords': ['lightweight', 'tiny', 'edge', 'efficient']},
                    {'year': 2024, 'title': '解码加速', 'desc': 'Spike Window Decoding、Zipformer、非自回归解码从解码侧降低延迟', 'keywords': ['fast decoding', 'zipformer', 'spike']},
                    {'year': 2025, 'title': '端侧LLM协同', 'desc': '边缘Speech-LLM、端云协同推理，小模型+云端大模型混合架构', 'keywords': ['edge', 'on-device', 'llm']},
                    {'year': 2026, 'title': '超低功耗部署', 'desc': '神经形态芯片、FPGA/ASIC专用加速器，毫瓦级语音推理', 'keywords': ['edge', 'low power']}
                ]
            },
            {
                'id': 'asr_multitask',
                'name': '多任务与跨模态',
                'desc': '从单一语音识别扩展到多说话人、代码切换、视听融合、LLM统一理解',
                'timeline': [
                    {'year': 2020, 'title': '多说话人ASR', 'desc': 'Multi-talker ASR、Speech Separation+ASR联合建模，解决多人说话场景', 'keywords': ['multi-speaker', 'multi-talker']},
                    {'year': 2021, 'title': '代码切换ASR', 'desc': '双语/多语混合语音识别，语码切换检测与建模', 'keywords': ['code-switch', 'code switch']},
                    {'year': 2023, 'title': '视听ASR融合', 'desc': 'Auto-AVSR、视觉信息辅助噪声环境语音识别，自动标注降低标注成本', 'keywords': ['audio-visual', 'avsr', 'visual']},
                    {'year': 2024, 'title': 'LLM统一语音理解', 'desc': 'Speech-LLM、SLAM-ASR实现语音到语义端到端理解，超越单纯转录', 'keywords': ['speech-llm', 'slam-asr', 'llm']},
                    {'year': 2025, 'title': '语音Agent与对话', 'desc': '多轮语音对话、实时语音交互Agent、情感感知语音理解', 'keywords': ['agent', 'dialogue', 'conversation']},
                    {'year': 2026, 'title': 'Omni-modal统一', 'desc': '音视频文本统一理解、多模态Agent、跨模态生成与推理', 'keywords': ['multi-modal', 'omni-modal']}
                ]
            }
        ]
    },
    'speech_synthesis': {
        'name': '语音合成 (TTS)',
        'color': '#e74c3c',
        'branches': [
            {
                'id': 'tts_vocoder',
                'name': '声码器发展',
                'desc': '从WaveNet到HiFi-GAN、Neural Codec，声码器质量与效率不断提升',
                'timeline': [
                    {'year': 2019, 'title': 'WaveGlow流式声码器', 'desc': '基于流的生成模型，实现高质量实时声码', 'keywords': ['waveglow', 'vocoder', 'flow']},
                    {'year': 2020, 'title': 'HiFi-GAN高效声码器', 'desc': '对抗训练生成高保真音频，速度远超WaveNet，成为TTS标准后端', 'keywords': ['hifigan', 'vocoder', 'gan']},
                    {'year': 2021, 'title': '神经编解码器', 'desc': 'SoundStream、EnCodec等学习离散音频表示，统一编码-解码', 'keywords': ['codec', 'neural codec', 'soundstream', 'encodec']},
                    {'year': 2023, 'title': '语言模型声码器', 'desc': 'Neural Codec LM将声码器与语言模型统一，文本直接生成离散音频单元', 'keywords': ['codec', 'neural codec']},
                    {'year': 2025, 'title': '扩散模型声码器', 'desc': 'Diffusion-based Vocoder提升音质，支持细粒度控制', 'keywords': ['diffusion', 'vocoder']},
                    {'year': 2026, 'title': '下一代音频生成', 'desc': '流匹配(Flow Matching)、一致性模型等更快更好的音频生成方法', 'keywords': ['flow matching', 'consistency']}
                ]
            },
            {
                'id': 'tts_e2e',
                'name': '端到端TTS',
                'desc': '从声学模型+声码器分离到VITS等端到端模型，消除级联误差',
                'timeline': [
                    {'year': 2019, 'title': 'Tacotron 2成熟', 'desc': '自回归注意力序列到序列，Tacotron 2成为TTS基线', 'keywords': ['tacotron']},
                    {'year': 2020, 'title': 'FastSpeech非自回归', 'desc': '基于Transformer的非自回归TTS，速度提升数百倍', 'keywords': ['fastspeech']},
                    {'year': 2020, 'title': 'VITS端到端统一', 'desc': '变分推断+对抗训练，文本直接到波形，消除声码器分离', 'keywords': ['vits']},
                    {'year': 2021, 'title': 'FastSpeech 2优化', 'desc': '精确时长预测与音高控制，提升合成自然度', 'keywords': ['fastspeech']},
                    {'year': 2023, 'title': 'Voicebox流式生成', 'desc': '非自回归流式生成，支持实时语音合成与编辑', 'keywords': ['voicebox']},
                    {'year': 2025, 'title': '统一生成框架', 'desc': 'Diffusion、Flow Matching统一声学建模与声码生成', 'keywords': ['diffusion', 'flow matching']}
                ]
            },
            {
                'id': 'tts_zeroshot',
                'name': '零样本与声音克隆',
                'desc': 'VALL-E、Voicebox等实现仅3秒提示即可克隆任意声音，多语言无缝切换',
                'timeline': [
                    {'year': 2022, 'title': 'SV2TTS初步克隆', 'desc': 'Speaker Verification to TTS，利用说话人嵌入实现有限克隆', 'keywords': ['voice cloning', 'sv2tts']},
                    {'year': 2023, 'title': 'VALL-E零样本合成', 'desc': 'OpenAI VALL-E用3秒提示语音即可克隆说话人，跨语言支持', 'keywords': ['valle', 'vall-e', 'zero-shot']},
                    {'year': 2023, 'title': 'Voicebox流式克隆', 'desc': 'Meta Voicebox支持流式非自回归生成，多语言零样本克隆', 'keywords': ['voicebox', 'zero-shot']},
                    {'year': 2024, 'title': 'OpenVoice开源克隆', 'desc': 'OpenVoice开源即时声音克隆，风格控制与跨语言支持', 'keywords': ['voice cloning', 'openvoice']},
                    {'year': 2025, 'title': 'StyleTTS 2情感控制', 'desc': '扩散模型+对抗训练精细化情感与风格控制，表现力大幅提升', 'keywords': ['styletts', 'emotional', 'style']},
                    {'year': 2026, 'title': '实时对话级克隆', 'desc': '实时情感动态变化、对话级上下文感知的声音克隆', 'keywords': ['real-time', 'conversation', 'emotional']}
                ]
            },
            {
                'id': 'tts_control',
                'name': '表现力控制',
                'desc': '情感、风格、韵律、多说话人、歌声等多维度精细控制',
                'timeline': [
                    {'year': 2020, 'title': '多说话人TTS', 'desc': '嵌入向量控制说话人身份，单一模型支持多说话人合成', 'keywords': ['multi-speaker', 'multi speaker']},
                    {'year': 2021, 'title': '情感与风格控制', 'desc': '参考编码器、风格令牌控制合成情感与说话风格', 'keywords': ['emotional', 'expressive', 'style']},
                    {'year': 2022, 'title': '歌声合成', 'desc': 'DiffSinger、VISinger等扩散模型歌声合成，音高精准控制', 'keywords': ['singing', 'vocoder']},
                    {'year': 2023, 'title': '细粒度韵律控制', 'desc': '音素级时长、音高、能量预测，支持细粒度韵律编辑', 'keywords': ['prosody', 'pitch', 'duration']},
                    {'year': 2024, 'title': '风格迁移与克隆', 'desc': '跨说话人风格迁移，任意风格到任意说话人的合成', 'keywords': ['style transfer', 'voice conversion']},
                    {'year': 2026, 'title': '全可控生成', 'desc': '自然语言描述控制情感、风格、场景、语速等多维度', 'keywords': ['controllable', 'prompt', 'text-guided']}
                ]
            },
            {
                'id': 'tts_realtime',
                'name': '实时与边缘优化',
                'desc': '从云端TTS到边缘实时合成，流式生成、低延迟、对话级响应',
                'timeline': [
                    {'year': 2020, 'title': '并行声码器', 'desc': 'Parallel WaveGAN、HiFi-GAN等并行生成，消除自回归瓶颈', 'keywords': ['parallel', 'fast', 'hifigan']},
                    {'year': 2021, 'title': '非自回归TTS', 'desc': 'FastSpeech、FastPitch等非自回归架构，合成速度提升百倍', 'keywords': ['non-autoregressive', 'fastspeech']},
                    {'year': 2023, 'title': '流式语音合成', 'desc': 'Voicebox、NaturalSpeech 2等支持流式实时生成', 'keywords': ['streaming', 'real-time']},
                    {'year': 2024, 'title': '语音Agent集成', 'desc': 'TTS与ASR、LLM集成，支持对话级实时语音交互', 'keywords': ['agent', 'voice agent', 'real-time']},
                    {'year': 2025, 'title': '端侧TTS部署', 'desc': '模型量化、蒸馏、专用架构将TTS部署到手机、IoT设备', 'keywords': ['edge', 'on-device', 'lightweight']},
                    {'year': 2026, 'title': '超低延迟对话', 'desc': '首包延迟<100ms，支持自然对话级实时响应', 'keywords': ['low latency', 'real-time', 'conversation']}
                ]
            }
        ]
    },
    'speaker_recognition': {
        'name': '说话人识别',
        'color': '#2ecc71',
        'branches': [
            {
                'id': 'spk_embedding',
                'name': '说话人嵌入演进',
                'desc': '从i-vector统计建模到深度x-vector、ECAPA-TDNN，嵌入表示越来越强大',
                'timeline': [
                    {'year': 2019, 'title': 'x-vector深度嵌入', 'desc': '时间延迟神经网络提取固定维度说话人嵌入，取代i-vector', 'keywords': ['x-vector', 'xvector']},
                    {'year': 2020, 'title': 'ECAPA-TDNN', 'desc': '高效通道注意力、传播与聚合TDNN，成为说话人验证标准', 'keywords': ['ecapa-tdnn', 'ecapa', 'tdnn']},
                    {'year': 2021, 'title': '自监督嵌入', 'desc': 'wav2vec、WavLM提取的表示用于说话人任务，无标注数据提升性能', 'keywords': ['wav2vec', 'self-supervised', 'embedding']},
                    {'year': 2022, 'title': '大规模嵌入', 'desc': '百万级说话人数据训练，提升跨域泛化与噪声鲁棒性', 'keywords': ['large-scale', 'embedding']},
                    {'year': 2024, 'title': 'Whisper嵌入', 'desc': 'Whisper编码器提取的表示用于说话人识别，多任务预训练优势', 'keywords': ['whisper', 'embedding']},
                    {'year': 2026, 'title': '统一表示', 'desc': '通用语音表示统一支持识别、验证、分割、情感等多任务', 'keywords': ['universal', 'representation']}
                ]
            },
            {
                'id': 'spk_diarization',
                'name': '说话人分割',
                'desc': '从聚类方法到端到端神经网络，解决"谁在什么时候说话"',
                'timeline': [
                    {'year': 2019, 'title': '聚类分割', 'desc': 'x-vector提取+谱聚类，传统说话人分割主流方法', 'keywords': ['diarization', 'clustering']},
                    {'year': 2020, 'title': '端到端分割', 'desc': 'EEND等端到端神经网络直接预测说话人活动', 'keywords': ['diarization', 'eend', 'end-to-end']},
                    {'year': 2021, 'title': '目标说话人提取', 'desc': 'TSE从混合语音中提取目标说话人，与分割互补', 'keywords': ['target speaker', 'tse', 'extraction']},
                    {'year': 2023, 'title': '联合ASR与分割', 'desc': 'Speaker-ASR联合建模，同时输出转录与说话人标签', 'keywords': ['joint', 'asr', 'diarization']},
                    {'year': 2024, 'title': 'Streaming分割', 'desc': '流式说话人分割，支持实时会议转录与直播', 'keywords': ['streaming', 'real-time', 'diarization']},
                    {'year': 2026, 'title': 'LLM辅助分割', 'desc': '大语言模型辅助长音频上下文理解，提升分割一致性', 'keywords': ['llm', 'diarization', 'context']}
                ]
            },
            {
                'id': 'spk_antispoof',
                'name': '语音防伪与深伪检测',
                'desc': 'ASVspoof竞赛推动语音防伪研究，检测合成语音、语音转换、重放攻击',
                'timeline': [
                    {'year': 2019, 'title': 'ASVspoof竞赛', 'desc': 'ASVspoof 2019数据集与评测基准建立，推动防伪研究标准化', 'keywords': ['asvspoof', 'anti-spoof', 'spoofing']},
                    {'year': 2020, 'title': 'GMM与深度检测', 'desc': '高斯混合模型与深度CNN/LSTM检测伪造语音', 'keywords': ['anti-spoof', 'deepfake', 'detection']},
                    {'year': 2021, 'title': 'ECAPA-TDNN检测', 'desc': 'ECAPA-TDNN用于防伪检测，注意力机制提升伪造特征捕获', 'keywords': ['ecapa-tdnn', 'anti-spoof']},
                    {'year': 2022, 'title': '部分伪造检测', 'desc': '音频编辑、部分篡改检测，从整段检测到细粒度定位', 'keywords': ['partial spoof', 'audio editing']},
                    {'year': 2023, 'title': '统一检测框架', 'desc': '覆盖合成语音、语音转换、重放攻击、音频编辑的统一检测', 'keywords': ['unified', 'deepfake', 'fake']},
                    {'year': 2025, 'title': '主动防御', 'desc': '语音水印、对抗训练、E2E-VGuard等工业级主动防御方案', 'keywords': ['watermark', 'adversarial', 'defense']}
                ]
            },
            {
                'id': 'spk_fewshot',
                'name': '少样本与开放集',
                'desc': '从闭集训练到少样本适应、开放集识别，提升真实场景泛化能力',
                'timeline': [
                    {'year': 2019, 'title': '度量学习', 'desc': 'Triplet Loss、Angular Softmax等度量学习方法提升判别性', 'keywords': ['metric learning', 'triplet', 'angular']},
                    {'year': 2020, 'title': '元学习适应', 'desc': 'MAML、Prototypical Network等元学习方法快速适应新说话人', 'keywords': ['meta learning', 'few-shot', 'prototypical']},
                    {'year': 2021, 'title': '自监督适应', 'desc': '对比学习、自监督预训练提升跨域泛化，减少对标注依赖', 'keywords': ['self-supervised', 'contrastive', 'domain adaptation']},
                    {'year': 2023, 'title': '生成式增强', 'desc': 'GAN/VAE生成伪样本，扩充训练数据，提升少样本性能', 'keywords': ['augmentation', 'gan', 'generative']},
                    {'year': 2024, 'title': '开放集识别', 'desc': '识别未知说话人，拒绝未注册身份，提升系统安全性', 'keywords': ['open-set', 'unknown', 'rejection']},
                    {'year': 2026, 'title': '持续学习', 'desc': '无需重训练持续添加新说话人，类增量学习适应动态场景', 'keywords': ['continual learning', 'incremental', 'lifelong']}
                ]
            },
            {
                'id': 'spk_multimodal',
                'name': '多模态识别',
                'desc': '结合面部、唇读、上下文信息提升识别鲁棒性，多模态融合成为趋势',
                'timeline': [
                    {'year': 2020, 'title': '视听说话人', 'desc': '视频面部信息与音频联合，提升噪声与静音场景识别', 'keywords': ['audio-visual', 'visual', 'face']},
                    {'year': 2021, 'title': '唇读辅助', 'desc': '唇读信息补充音频缺失，视觉前端增强说话人判别', 'keywords': ['lip reading', 'visual', 'av']},
                    {'year': 2022, 'title': '跨模态嵌入', 'desc': '统一嵌入空间对齐音频与视觉表示，跨模态检索与验证', 'keywords': ['cross-modal', 'embedding', 'multimodal']},
                    {'year': 2023, 'title': '上下文感知', 'desc': '文本内容、对话上下文辅助说话人识别，超越纯声学特征', 'keywords': ['context', 'text', 'dialogue']},
                    {'year': 2024, 'title': '多模态融合', 'desc': 'Transformer融合音视文多模态信息，统一说话人表示', 'keywords': ['multimodal', 'fusion', 'transformer']},
                    {'year': 2026, 'title': '全模态Agent', 'desc': '多模态Agent统一处理音视频，说话人识别融入通用理解', 'keywords': ['agent', 'multimodal', 'unified']}
                ]
            }
        ]
    },
    'sound_classification': {
        'name': '声音分类',
        'color': '#f39c12',
        'branches': [
            {
                'id': 'cls_deep',
                'name': '深度学习架构',
                'desc': '从CNN到ResNet、Transformer、CLAP，声音分类模型不断进化',
                'timeline': [
                    {'year': 2019, 'title': 'CNN基线', 'desc': 'VGGish、YAMNet等CNN架构成为音频分类基线', 'keywords': ['cnn', 'vggish', 'yamnet']},
                    {'year': 2020, 'title': 'ResNet与EfficientNet', 'desc': '更深的残差网络与高效网络提升分类精度与效率', 'keywords': ['resnet', 'efficientnet', 'cnn']},
                    {'year': 2021, 'title': 'Transformer音频', 'desc': 'AST、SSAST等将Vision Transformer应用于音频分类', 'keywords': ['transformer', 'ast', 'ssast']},
                    {'year': 2022, 'title': 'Audio Spectrogram Transformer', 'desc': 'AST纯Transformer处理音频谱图，无卷积设计', 'keywords': ['ast', 'transformer']},
                    {'year': 2023, 'title': 'CLAP对比学习', 'desc': '对比语言-音频预训练，文本描述引导音频分类', 'keywords': ['clap', 'contrastive', 'language']},
                    {'year': 2025, 'title': '多模态大模型', 'desc': 'Qwen-Audio、BEATs等统一音频理解与分类', 'keywords': ['multimodal', 'beats', 'qwen']}
                ]
            },
            {
                'id': 'cls_ssl',
                'name': '自监督与弱监督',
                'desc': '从无标注音频学习表示，弱监督解决标签稀缺问题',
                'timeline': [
                    {'year': 2019, 'title': '弱监督学习', 'desc': '多实例学习、注意力池化解决弱标签音频事件检测', 'keywords': ['weakly supervised', 'mil', 'attention']},
                    {'year': 2020, 'title': '对比学习', 'desc': 'SimCLR、MoCo等对比学习方法应用于音频表示学习', 'keywords': ['contrastive', 'simclr', 'moco']},
                    {'year': 2021, 'title': '掩码预测', 'desc': 'MAE、BEATs等掩码自编码器学习音频表示', 'keywords': ['mae', 'masked', 'beats']},
                    {'year': 2022, 'title': 'wav2vec音频', 'desc': 'wav2vec 2.0、HuBERT等预训练模型应用于音频下游任务', 'keywords': ['wav2vec', 'hubert', 'self-supervised']},
                    {'year': 2023, 'title': '大规模预训练', 'desc': '百万小时无标注音频预训练，音频基础模型', 'keywords': ['large-scale', 'pretraining', 'foundation']},
                    {'year': 2025, 'title': '统一音频理解', 'desc': '通用音频编码器支持分类、检测、 captioning 等多任务', 'keywords': ['universal', 'foundation', 'understanding']}
                ]
            },
            {
                'id': 'cls_fewshot',
                'name': '少样本与零样本',
                'desc': '元学习、迁移学习、语言模型引导实现零样本音频分类',
                'timeline': [
                    {'year': 2019, 'title': '迁移学习', 'desc': 'ImageNet预训练迁移到音频分类，跨域知识迁移', 'keywords': ['transfer learning', 'pretrained']},
                    {'year': 2020, 'title': '元学习', 'desc': 'Prototypical Network、MAML等快速适应新类别', 'keywords': ['meta learning', 'few-shot', 'prototypical']},
                    {'year': 2021, 'title': '自监督微调', 'desc': '预训练+少量标注微调，提升少样本场景性能', 'keywords': ['self-supervised', 'fine-tuning', 'few-shot']},
                    {'year': 2022, 'title': '语言-音频对齐', 'desc': 'CLIP风格语言-音频对比学习，文本描述分类', 'keywords': ['clap', 'language', 'zero-shot']},
                    {'year': 2023, 'title': '零样本分类', 'desc': '无需训练样本，仅用文本描述即可分类新类别', 'keywords': ['zero-shot', 'text-guided', 'prompt']},
                    {'year': 2025, 'title': '开放词汇', 'desc': '任意词汇描述分类，不受预定义类别限制', 'keywords': ['open-vocabulary', 'open set', 'general']}
                ]
            },
            {
                'id': 'cls_apps',
                'name': '应用场景拓展',
                'desc': '从音频事件检测扩展到场景识别、音乐分类、健康音频、异常检测',
                'timeline': [
                    {'year': 2019, 'title': '音频事件检测', 'desc': 'DCASE竞赛推动音频事件检测研究，家庭、城市、工业场景', 'keywords': ['audio event', 'sound event', 'dcase']},
                    {'year': 2020, 'title': '声学场景识别', 'desc': '办公室、街道、餐厅等场景识别，上下文感知', 'keywords': ['scene classification', 'acoustic scene']},
                    {'year': 2021, 'title': '音乐分类', 'desc': '音乐流派、乐器、情感分类，音乐信息检索', 'keywords': ['music classification', 'genre', 'mirex']},
                    {'year': 2022, 'title': '健康音频', 'desc': '咳嗽、呼吸、心音分析，音频用于健康监测与疾病筛查', 'keywords': ['health', 'medical', 'cough', 'respiratory']},
                    {'year': 2023, 'title': '异常检测', 'desc': '工业异常声音检测、设备故障预警，无需大量异常样本', 'keywords': ['anomaly detection', 'industrial', 'fault']},
                    {'year': 2025, 'title': '多任务统一', 'desc': '单一模型支持事件检测、场景识别、异常检测等多任务', 'keywords': ['multi-task', 'unified', 'general']}
                ]
            }
        ]
    },
    'sound_separation': {
        'name': '声音分离',
        'color': '#1abc9c',
        'branches': [
            {
                'id': 'sep_classic',
                'name': '传统信号处理',
                'desc': 'ICA、Beamforming、NMF等传统方法奠定分离基础',
                'timeline': [
                    {'year': 2019, 'title': '深度聚类', 'desc': 'Deep Clustering用神经网络学习嵌入，K-means聚类分离', 'keywords': ['deep clustering', 'embedding', 'clustering']},
                    {'year': 2020, 'title': '时频掩码', 'desc': '理想二值/比率掩码，深度学习估计时频掩码实现分离', 'keywords': ['mask', 'time-frequency', 'spectrogram']},
                    {'year': 2020, 'title': 'Beamforming', 'desc': '多麦克风波束形成，空间信息辅助分离，会议场景应用', 'keywords': ['beamforming', 'multi-channel', 'spatial']},
                    {'year': 2021, 'title': 'NMF扩展', 'desc': '非负矩阵分解扩展，半监督与稀疏约束改进分离', 'keywords': ['nmf', 'non-negative', 'sparse']}
                ]
            },
            {
                'id': 'sep_deep',
                'name': '深度分离网络',
                'desc': '从时域到频域，深度网络实现端到端语音分离',
                'timeline': [
                    {'year': 2019, 'title': 'U-Net分离', 'desc': 'U-Net编码器-解码器架构，频谱图到频谱图映射', 'keywords': ['u-net', 'unet', 'encoder-decoder']},
                    {'year': 2020, 'title': 'Conv-TasNet', 'desc': '纯时域卷积网络，直接波形到波形分离，超越时频方法', 'keywords': ['conv-tasnet', 'tasnet', 'time-domain']},
                    {'year': 2021, 'title': 'DPRNN双路径', 'desc': '双路径循环网络， intra+inter chunk建模，长序列处理', 'keywords': ['dprnn', 'dual-path', 'rnn']},
                    {'year': 2021, 'title': 'SepFormer', 'desc': 'Transformer分离，自注意力捕获长程依赖，超越RNN', 'keywords': ['sepformer', 'transformer', 'attention']},
                    {'year': 2022, 'title': 'TF-GridNet', 'desc': '时频网格网络，统一时频与纯时域优势', 'keywords': ['gridnet', 'tf-gridnet']},
                    {'year': 2023, 'title': '大规模分离', 'desc': '大规模数据集训练，提升真实场景泛化能力', 'keywords': ['large-scale', 'dataset', 'wsj0']}
                ]
            },
            {
                'id': 'sep_target',
                'name': '目标说话人提取',
                'desc': '从混合语音中提取目标说话人，SpeakerBeam、VoiceFilter等方法',
                'timeline': [
                    {'year': 2019, 'title': 'SpeakerBeam', 'desc': '目标说话人嵌入引导分离，选择性提取目标语音', 'keywords': ['speakerbeam', 'target speaker', 'tse']},
                    {'year': 2020, 'title': 'VoiceFilter', 'desc': 'Google VoiceFilter，目标说话人注册与提取', 'keywords': ['voicefilter', 'target', 'extraction']},
                    {'year': 2021, 'title': 'Personalized分离', 'desc': '少量目标语音注册，个性化分离模型快速适应', 'keywords': ['personalized', 'enrollment', 'adaptation']},
                    {'year': 2022, 'title': 'Streaming TSE', 'desc': '流式目标说话人提取，支持实时会议与直播', 'keywords': ['streaming', 'real-time', 'tse']},
                    {'year': 2023, 'title': 'TSE与ASR联合', 'desc': '目标说话人提取与语音识别联合优化，端到端管道', 'keywords': ['joint', 'asr', 'tse']},
                    {'year': 2025, 'title': '语言查询分离', 'desc': '自然语言描述目标（如"提取男性的声音"），无需注册', 'keywords': ['language-queried', 'text-guided', 'natural language']}
                ]
            },
            {
                'id': 'sep_music',
                'name': '音乐源分离',
                'desc': '将混合音乐分离为人声、鼓、贝斯、其他乐器等独立音轨',
                'timeline': [
                    {'year': 2019, 'title': 'U-Net音乐分离', 'desc': 'U-Net架构用于音乐源分离，MUSDB18数据集基准', 'keywords': ['music separation', 'u-net', 'musdb']},
                    {'year': 2020, 'title': 'Open-Unmix', 'desc': '开源音乐分离框架，成为社区标准基线', 'keywords': ['open-unmix', 'umx', 'music']},
                    {'year': 2021, 'title': 'Demucs', 'desc': 'Facebook Demucs，时域+频域混合架构，SOTA音乐分离', 'keywords': ['demucs', 'music', 'source separation']},
                    {'year': 2022, 'title': 'Hybrid Demucs', 'desc': '混合时域与频域表示，提升乐器分离质量', 'keywords': ['demucs', 'hybrid', 'music']},
                    {'year': 2023, 'title': 'HTDemucs', 'desc': '高分辨率Demucs，支持更多乐器类别与更高音质', 'keywords': ['htdemucs', 'high quality', 'music']},
                    {'year': 2025, 'title': '生成式分离', 'desc': 'Diffusion、Flow Matching用于音乐源分离，生成式方法提升音质', 'keywords': ['diffusion', 'music', 'generative']}
                ]
            },
            {
                'id': 'sep_realtime',
                'name': '实时与噪声抑制',
                'desc': '从离线分离到流式实时处理，降噪与分离一体化',
                'timeline': [
                    {'year': 2019, 'title': '降噪神经网络', 'desc': 'RNNoise等轻量神经网络实时降噪，用于通信与录音', 'keywords': ['noise suppression', 'denoising', 'rnnnoise']},
                    {'year': 2020, 'title': '因果分离', 'desc': '因果卷积、在线处理，支持实时流式分离', 'keywords': ['causal', 'streaming', 'real-time']},
                    {'year': 2021, 'title': '感知优化', 'desc': ' perceptual loss、STOI/PESQ优化，提升人耳感知质量', 'keywords': ['perceptual', 'stoi', 'pesq']},
                    {'year': 2022, 'title': '全频带处理', 'desc': '全频带48kHz处理，超越传统窄带/宽带限制', 'keywords': ['fullband', '48khz', 'high quality']},
                    {'year': 2023, 'title': '分离+增强联合', 'desc': '语音分离与增强联合建模，统一去噪与分离', 'keywords': ['joint', 'enhancement', 'separation']},
                    {'year': 2025, 'title': '超低延迟', 'desc': '<10ms延迟，支持实时通信、游戏、VR/AR场景', 'keywords': ['low latency', 'real-time', 'communication']}
                ]
            }
        ]
    }
}

# 为每个时间线节点匹配论文
for sd, sd_data in subdomain_branches.items():
    papers = all_papers[sd]
    for branch in sd_data['branches']:
        for node in branch['timeline']:
            node['papers'] = []
            year = node['year']
            keywords = [kw.lower() for kw in node['keywords']]
            # 匹配该年份附近（±1年）且标题包含关键词的论文
            matched = []
            for p in papers:
                if abs(p['year'] - year) <= 1:
                    title_lower = p['title'].lower()
                    if any(kw in title_lower for kw in keywords):
                        matched.append(p)
            # 如果没匹配到，按年份匹配前5篇
            if not matched:
                matched = [p for p in papers if p['year'] == year or p['year'] == year - 1][:5]
            # 如果还没匹配到，按年份匹配
            if not matched:
                matched = [p for p in papers if p['year'] == year][:5]
            node['papers'] = matched[:5]

# 当前日期
today = datetime.date.today()
update_date = today.strftime("%Y年%m月%d日")
next_update = (today + datetime.timedelta(days=7)).strftime("%Y年%m月%d日")

# 统计
stats = {sd: len(papers) for sd, papers in all_papers.items()}
total = sum(stats.values())
year_min = min(p['year'] for sd in all_papers for p in all_papers[sd] if p['year'] > 0)
year_max = max(p['year'] for sd in all_papers for p in all_papers[sd] if p['year'] > 0)
new_count = sum(1 for sd in all_papers for p in all_papers[sd] if p['is_new'])

print(f"Total papers: {total}")
print(f"Year range: {year_min}-{year_max}")
print(f"New papers (2025+): {new_count}")
for sd, count in stats.items():
    print(f"  {sd}: {count}")

# 保存数据
with open(os.path.join(base_dir, 'subdomain_branches.json'), 'w', encoding='utf-8') as f:
    json.dump(subdomain_branches, f, ensure_ascii=False, indent=2)

print("\nData saved to subdomain_branches.json")
