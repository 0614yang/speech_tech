import json, os, html as html_module, datetime

base_dir = r"C:\Users\chend\Documents\kimi\workspace\research\speech_tech"

# Read data
with open(os.path.join(base_dir, 'subdomain_branches.json'), 'r', encoding='utf-8') as f:
    subdomain_data = json.load(f)

with open(os.path.join(base_dir, 'trends_data.json'), 'r', encoding='utf-8') as f:
    trends_data_raw = json.load(f)

trends = trends_data_raw['trends']
all_papers = trends_data_raw['papers']

# Date
today = datetime.date.today()
update_date = today.strftime("%Y年%m月%d日")
next_update = (today + datetime.timedelta(days=7)).strftime("%Y年%m月%d日")

# Stats
total = len(all_papers)
year_min = min(p['year'] for p in all_papers if p['year'] > 0)
year_max = max(p['year'] for p in all_papers if p['year'] > 0)
new_count = sum(1 for p in all_papers if p.get('is_new', False))

subdomain_stats = {sd: len([p for p in all_papers if p['subdomain'] == sd]) for sd in subdomain_data.keys()}

# Build HTML parts
parts = []

# CSS
parts.append('''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>SpeechTech Hub | 语音技术文献与发展趋势</title><style>
:root{--primary:#667eea;--secondary:#764ba2;--bg:#f8fafc;--card:#ffffff;--text:#1e293b;--text-light:#64748b;--border:#e2e8f0;--shadow:0 4px 20px rgba(0,0,0,0.08);--radius:16px;--new:#ff6b6b;--new-bg:#fff0f0;--accent:#3498db;}
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--text);line-height:1.6;}

/* Nav */
.nav{position:sticky;top:0;z-index:100;background:rgba(255,255,255,0.95);backdrop-filter:blur(10px);border-bottom:1px solid var(--border);padding:0 20px;}
.nav-inner{max-width:1400px;margin:0 auto;display:flex;align-items:center;gap:30px;height:60px;}
.nav-logo{font-size:1.3em;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.nav-tabs{display:flex;gap:5px;}
.nav-tab{padding:8px 20px;border-radius:8px;cursor:pointer;font-size:14px;font-weight:500;transition:all 0.3s;color:var(--text-light);border:none;background:transparent;}
.nav-tab:hover{background:var(--bg);color:var(--text);}
.nav-tab.active{background:linear-gradient(135deg,var(--primary),var(--secondary));color:white;}
.nav-info{margin-left:auto;font-size:12px;color:var(--text-light);display:flex;align-items:center;gap:10px;}
.nav-info .dot{width:8px;height:8px;border-radius:50%;background:#4cd964;animation:pulse 2s infinite;}
@keyframes pulse{0%{opacity:1;}50%{opacity:0.5;}100%{opacity:1;}}

/* Header */
.header{background:linear-gradient(135deg,#667eea 0%,#764ba2 50%,#f093fb 100%);color:white;padding:50px 20px 80px;text-align:center;position:relative;overflow:hidden;}
.header::before{content:'';position:absolute;top:-50%;left:-50%;width:200%;height:200%;background:radial-gradient(circle,rgba(255,255,255,0.1) 1px,transparent 1px);background-size:30px 30px;animation:move 20s linear infinite;}
@keyframes move{0%{transform:translate(0,0);}100%{transform:translate(30px,30px);}}
.header h1{font-size:2.8em;font-weight:800;margin-bottom:12px;position:relative;text-shadow:0 2px 10px rgba(0,0,0,0.2);}
.header p{font-size:1.1em;opacity:0.9;position:relative;}
.update-badge{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,0.2);padding:8px 20px;border-radius:30px;margin-top:16px;font-size:0.9em;backdrop-filter:blur(10px);}

.container{max-width:1400px;margin:0 auto;padding:0 20px;}
.stats-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;margin-top:-50px;position:relative;z-index:10;margin-bottom:40px;}
.stat-card{background:var(--card);border-radius:var(--radius);padding:24px;text-align:center;box-shadow:var(--shadow);transition:transform 0.3s;}
.stat-card:hover{transform:translateY(-4px);}
.stat-card .num{font-size:2.2em;font-weight:800;background:linear-gradient(135deg,var(--primary),var(--secondary));-webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.stat-card .label{color:var(--text-light);font-size:0.9em;margin-top:4px;}
.stat-card .new-tag{color:var(--new);font-size:0.8em;font-weight:600;}

/* Section */
.section{margin:40px 0;}
.section-title{text-align:center;font-size:1.8em;margin-bottom:30px;color:var(--text);}
.section-subtitle{text-align:center;color:var(--text-light);margin-bottom:30px;font-size:0.95em;}

/* Subdomain sidebar layout */
.sd-layout{display:flex;gap:20px;align-items:flex-start;}

.sd-sidebar{flex:0 0 220px;position:sticky;top:80px;align-self:flex-start;z-index:50;}
.sd-sidebar .sd-tabs{display:flex;flex-direction:column;gap:8px;}
.sd-sidebar .sd-tab{padding:14px 16px;border-radius:10px;cursor:pointer;font-size:14px;font-weight:500;border:none;background:var(--card);box-shadow:var(--shadow);transition:all 0.3s;color:var(--text-light);text-align:left;width:100%;display:flex;align-items:center;gap:8px;position:relative;overflow:hidden;}
.sd-sidebar .sd-tab:hover{transform:translateX(4px);background:var(--bg);}
.sd-sidebar .sd-tab.active{color:white;box-shadow:0 4px 15px rgba(0,0,0,0.2);}
.sd-sidebar .sd-tab.active::before{content:'';position:absolute;left:0;top:0;bottom:0;width:4px;border-radius:2px;}
.sd-sidebar .sd-tab .sd-count{font-size:11px;opacity:0.7;margin-left:auto;}

.sd-main{flex:1;min-width:0;}

/* Branch cards */
.branch-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(500px,1fr));gap:20px;}
.branch-card{background:var(--card);border-radius:var(--radius);padding:24px;box-shadow:var(--shadow);border-left:4px solid;}
.branch-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:12px;}
.branch-name{font-size:1.15em;font-weight:700;}
.branch-desc{color:var(--text-light);font-size:0.85em;margin-bottom:16px;line-height:1.5;}

/* Branch timeline */
.branch-timeline{position:relative;padding:15px 0;}
.branch-timeline::before{content:'';position:absolute;top:35px;left:0;right:0;height:3px;background:var(--border);border-radius:2px;}
.timeline-nodes{display:flex;gap:0;overflow-x:auto;padding:10px 0;position:relative;}
.timeline-node{flex:0 0 140px;text-align:center;position:relative;cursor:pointer;padding:0 8px;}
.timeline-node-dot{width:14px;height:14px;border-radius:50%;background:var(--card);border:3px solid var(--border);margin:0 auto 8px;position:relative;z-index:2;transition:all 0.3s;}
.timeline-node:hover .timeline-node-dot{border-color:var(--primary);transform:scale(1.3);background:var(--primary);}
.timeline-node-year{font-size:0.85em;font-weight:700;color:var(--text-light);margin-bottom:4px;}
.timeline-node-title{font-size:0.75em;color:var(--text);font-weight:600;line-height:1.3;}

/* Node detail popup */
.node-detail{display:none;margin-top:15px;padding:16px;background:var(--bg);border-radius:12px;animation:fadeIn 0.3s ease;}
.node-detail.active{display:block;}
.node-detail-title{font-weight:700;margin-bottom:6px;font-size:0.95em;}
.node-detail-desc{font-size:0.85em;color:var(--text-light);margin-bottom:12px;}
.node-papers{display:flex;flex-direction:column;gap:8px;}
.node-paper{display:flex;align-items:center;gap:10px;padding:8px 12px;background:var(--card);border-radius:8px;font-size:0.8em;}
.node-paper .p-year{min-width:36px;font-weight:700;color:var(--text-light);}
.node-paper .p-title{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.node-paper .p-new{background:var(--new);color:white;padding:1px 5px;border-radius:3px;font-size:0.7em;font-weight:600;}
.node-paper .p-link a{color:var(--primary);text-decoration:none;font-size:0.85em;}
.node-paper .p-link a:hover{text-decoration:underline;}

/* Trend cards (existing) */
.trend-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(380px,1fr));gap:20px;}
.trend-card{background:var(--card);border-radius:var(--radius);padding:24px;box-shadow:var(--shadow);cursor:pointer;transition:all 0.3s;border-left:4px solid;position:relative;overflow:hidden;}
.trend-card:hover{transform:translateY(-4px);box-shadow:0 12px 40px rgba(0,0,0,0.12);}
.trend-card .trend-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:10px;}
.trend-card .trend-name{font-size:1.15em;font-weight:700;}
.trend-card .trend-en{font-size:0.75em;color:var(--text-light);}
.trend-card .trend-count{background:var(--bg);padding:3px 10px;border-radius:15px;font-size:0.8em;font-weight:600;}
.trend-card .trend-new{color:var(--new);font-size:0.75em;font-weight:600;}
.trend-card .trend-desc{color:var(--text-light);font-size:0.85em;line-height:1.5;margin-bottom:12px;}
.trend-card .milestones{margin-bottom:10px;}
.trend-card .milestone{display:flex;align-items:baseline;gap:6px;font-size:0.8em;margin-bottom:4px;}
.trend-card .milestone-year{font-weight:700;min-width:36px;}
.trend-card .milestone-text{color:var(--text-light);}
.trend-card .expand-hint{text-align:center;color:var(--primary);font-size:0.8em;margin-top:8px;}
.trend-detail{display:none;margin-top:15px;padding-top:15px;border-top:1px solid var(--border);}
.trend-detail.active{display:block;animation:fadeIn 0.3s ease;}
.paper-list{max-height:350px;overflow-y:auto;}
.paper-item{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid var(--border);font-size:0.85em;}
.paper-item:last-child{border-bottom:none;}
.paper-item .p-year{min-width:36px;font-weight:700;color:var(--text-light);}
.paper-item .p-title{flex:1;}
.paper-item .p-new{background:var(--new);color:white;padding:1px 5px;border-radius:3px;font-size:0.7em;}
.paper-item .p-link a{color:var(--primary);text-decoration:none;font-size:0.8em;}

/* Library */
.library-section{background:var(--card);border-radius:var(--radius);padding:24px;box-shadow:var(--shadow);margin-top:30px;}
.search-box{display:flex;gap:10px;margin-bottom:15px;flex-wrap:wrap;}
.search-box input{flex:1;min-width:200px;padding:10px 14px;border:2px solid var(--border);border-radius:8px;font-size:14px;outline:none;}
.search-box input:focus{border-color:var(--primary);}
.search-box select{padding:10px 14px;border:2px solid var(--border);border-radius:8px;font-size:14px;background:white;}
.result-count{color:var(--text-light);font-size:0.85em;margin-bottom:10px;}
.lib-table{width:100%;border-collapse:collapse;font-size:13px;}
.lib-table th{background:var(--bg);padding:10px;text-align:left;font-weight:600;color:var(--text-light);position:sticky;top:0;}
.lib-table td{padding:10px;border-bottom:1px solid var(--border);vertical-align:top;}
.lib-table tr:hover{background:var(--bg);}
.lib-table tr.new-row{background:var(--new-bg);}
.lib-table tr.new-row:hover{background:#ffe0e0;}
.lib-table .lib-title{max-width:300px;}
.tech-tag{display:inline-block;background:#e0e7ff;color:var(--primary);padding:2px 6px;border-radius:3px;font-size:10px;margin:1px;}
.new-tag-small{background:var(--new);color:white;padding:1px 4px;border-radius:3px;font-size:9px;margin-left:4px;}
.btn{display:inline-block;padding:4px 10px;background:var(--primary);color:white;text-decoration:none;border-radius:5px;font-size:11px;}
.btn:hover{background:var(--secondary);}

.footer{text-align:center;padding:30px 20px;color:var(--text-light);font-size:0.85em;border-top:1px solid var(--border);margin-top:40px;}
.footer a{color:var(--primary);text-decoration:none;}

.hidden{display:none !important;}
@keyframes fadeIn{from{opacity:0;transform:translateY(-10px);}to{opacity:1;transform:translateY(0);}}

@media(max-width:768px){.header h1{font-size:2em;}.nav-inner{flex-wrap:wrap;height:auto;padding:10px 0;}.nav-tabs{margin:10px 0;}.branch-grid,.trend-grid{grid-template-columns:1fr;}.timeline-node{flex:0 0 120px;}.sd-layout{flex-direction:column;}.sd-sidebar{position:static;flex:1 1 auto;width:100%;}.sd-sidebar .sd-tabs{flex-direction:row;overflow-x:auto;flex-wrap:nowrap;}.sd-sidebar .sd-tab{flex:0 0 auto;padding:10px 14px;white-space:nowrap;}}
</style></head><body>
''')

# Nav
parts.append('''<div class="nav"><div class="nav-inner">
<div class="nav-logo">🎙️ SpeechTech Hub</div>
<div class="nav-tabs">
<button class="nav-tab active" onclick="switchMainTab('subdomain')">📂 子领域文献</button>
<button class="nav-tab" onclick="switchMainTab('trend')">📈 技术趋势</button>
</div>
<div class="nav-info"><div class="dot"></div><span>更新: ''')
parts.append(update_date)
parts.append(''' · 每周日更新</span></div>
</div></div>
''')

# Header
parts.append(f'<div class="header"><h1>SpeechTech Hub</h1><p>语音技术文献库与发展趋势 · {total}篇文献 · {year_min}-{year_max}</p><div class="update-badge"><div class="dot"></div><span>最后更新：{update_date} · 每周日自动更新 · 下次更新：{next_update}</span></div></div>')

parts.append('<div class="container">')

# Stats
parts.append('<div class="stats-row">')
parts.append(f'<div class="stat-card"><div class="num">{total}</div><div class="label">收录文献</div></div>')
parts.append(f'<div class="stat-card"><div class="num">5</div><div class="label">子领域</div></div>')
parts.append(f'<div class="stat-card"><div class="num">10</div><div class="label">技术趋势</div></div>')
parts.append(f'<div class="stat-card"><div class="num">{new_count}</div><div class="label">本周新增</div><div class="new-tag">{year_max}年最新</div></div>')
parts.append('</div>')

# ============ SUBDOMAIN SECTION ============
parts.append('<div id="section-subdomain" class="section">')
parts.append('<h2 class="section-title">📂 按子领域分类</h2>')
parts.append('<p class="section-subtitle">5大语音技术子领域，每个领域的技术分支与发展历程 · 时间线上的文献可点击下载</p>')

# Subdomain tabs - left sidebar layout
sd_colors = {'speech_recognition': '#667eea', 'speech_synthesis': '#e74c3c', 'speaker_recognition': '#2ecc71', 'sound_classification': '#f39c12', 'sound_separation': '#1abc9c'}
sd_names = {'speech_recognition': '语音识别', 'speech_synthesis': '语音合成', 'speaker_recognition': '说话人识别', 'sound_classification': '声音分类', 'sound_separation': '声音分离'}

parts.append('<div class="sd-layout">')
parts.append('<div class="sd-sidebar">')
parts.append('<div class="sd-tabs">')
for i, sd in enumerate(subdomain_data.keys()):
    active = ' active' if i == 0 else ''
    color = sd_colors.get(sd, '#667eea')
    count = subdomain_stats.get(sd, 0)
    active_style = f'style="background:{color};color:white;"' if i == 0 else f'style="border-left:4px solid {color};"'
    parts.append(f'<button class="sd-tab{active}" {active_style} data-sd="{sd}" onclick="switchSdTab(\'{sd}\', \'{color}\')">{sd_names.get(sd, sd)}<span class="sd-count">{count}</span></button>')
parts.append('</div>')
parts.append('</div>')  # end sidebar

# Subdomain content - right area
parts.append('<div class="sd-main">')
for i, (sd, sd_data) in enumerate(subdomain_data.items()):
    hidden = ' hidden' if i > 0 else ''
    color = sd_colors.get(sd, '#667eea')
    parts.append(f'<div id="sd-content-{sd}" class="sd-content{hidden}">')
    parts.append(f'<div class="branch-grid">')
    
    for branch in sd_data['branches']:
        parts.append(f'<div class="branch-card" style="border-left-color:{color}">')
        parts.append(f'<div class="branch-header"><div class="branch-name">{html_module.escape(branch["name"])}</div></div>')
        parts.append(f'<div class="branch-desc">{html_module.escape(branch["desc"])}</div>')
        
        # Timeline
        parts.append('<div class="branch-timeline"><div class="timeline-nodes">')
        for j, node in enumerate(branch['timeline']):
            parts.append(f'<div class="timeline-node" onmouseenter="showNodeHover(this, \'{sd}_{branch["id"]}_{j}\')">')
            parts.append(f'<div class="timeline-node-dot" style="border-color:{color}"></div>')
            parts.append(f'<div class="timeline-node-year">{node["year"]}</div>')
            parts.append(f'<div class="timeline-node-title">{html_module.escape(node["title"])}</div>')
            parts.append('</div>')
        parts.append('</div></div>')
        
        # Node details (hidden by default)
        for j, node in enumerate(branch['timeline']):
            parts.append(f'<div class="node-detail" id="node-detail-{sd}_{branch["id"]}_{j}" onmouseenter="cancelHideNode(\'{sd}_{branch["id"]}_{j}\')" onmouseleave="hideNodeDetail(\'{sd}_{branch["id"]}_{j}\')">')
            parts.append(f'<div class="node-detail-title">{html_module.escape(node["title"])} ({node["year"]})</div>')
            parts.append(f'<div class="node-detail-desc">{html_module.escape(node["desc"])}</div>')
            
            # Collect papers: use JSON pre-assigned first, or dynamically match from all_papers
            node_papers = node.get('papers', []) or []
            if not node_papers:
                # Dynamic matching from all_papers pool
                node_year = node['year']
                keywords = [kw.lower() for kw in node.get('keywords', [])]
                matched = []
                
                # Try strict match: same subdomain + year ±1 + keywords
                for p in all_papers:
                    if p.get('subdomain') != sd:
                        continue
                    py = p.get('year', 0)
                    if abs(py - node_year) > 2:  # within ±2 year
                        continue
                    title_lower = p.get('title', '').lower()
                    if keywords and any(kw in title_lower for kw in keywords):
                        matched.append(p)
                
                # Fallback 1: same subdomain + year ±2, no keyword filter
                if not matched:
                    for p in all_papers:
                        if p.get('subdomain') != sd:
                            continue
                        py = p.get('year', 0)
                        if abs(py - node_year) > 2:
                            continue
                        matched.append(p)
                
                # Fallback 2: any subdomain + keywords + year ±2
                if not matched and keywords:
                    for p in all_papers:
                        py = p.get('year', 0)
                        if abs(py - node_year) > 3:
                            continue
                        title_lower = p.get('title', '').lower()
                        if any(kw in title_lower for kw in keywords):
                            matched.append(p)
                
                # Fallback 3: same subdomain, any year, just pick recent ones
                if not matched:
                    subdomain_papers = [p for p in all_papers if p.get('subdomain') == sd and p.get('year', 0) > 0]
                    matched = sorted(subdomain_papers, key=lambda x: -x.get('year', 0))[:5]
                
                # Deduplicate by arxiv_id, keep is_new ones first, then newest year
                seen = set()
                deduped = []
                for p in sorted(matched, key=lambda x: (-x.get('is_new', False), -x.get('year', 0))):
                    aid = p.get('arxiv_id', '')
                    if aid and aid not in seen:
                        seen.add(aid)
                        deduped.append(p)
                node_papers = deduped[:5]
            
            if node_papers:
                parts.append('<div class="node-papers">')
                for p in node_papers[:5]:
                    new_badge = '<span class="p-new">NEW</span>' if p.get('is_new') else ''
                    title_short = html_module.escape(p['title'][:50] + ('...' if len(p['title']) > 50 else ''))
                    parts.append(f'<div class="node-paper"><span class="p-year">{p["year"]}</span><span class="p-title">{title_short}{new_badge}</span><span class="p-link"><a href="https://arxiv.org/pdf/{p["arxiv_id"]}" target="_blank">PDF</a> · <a href="https://arxiv.org/abs/{p["arxiv_id"]}" target="_blank">摘要</a></span></div>')
                parts.append('</div>')
            else:
                parts.append('<div class="node-papers" style="color:#888;font-size:0.8em;">该时期文献正在整理中</div>')
            parts.append('</div>')
        
        parts.append('</div>')
    
    parts.append('</div></div>')  # end branch-grid, sd-content

parts.append('</div>')  # end sd-main
parts.append('</div>')  # end sd-layout
parts.append('</div>')  # end subdomain section

# ============ TREND SECTION ============
parts.append('<div id="section-trend" class="section hidden">')
parts.append('<h2 class="section-title">📈 跨领域技术趋势</h2>')
parts.append('<p class="section-subtitle">10大跨领域核心技术趋势，融合多个子领域的研究热点 · 点击卡片展开代表文献</p>')
parts.append('<div class="trend-grid">')

for t in trends:
    tc = html_module.escape(t['color'])
    name = html_module.escape(t['name'])
    en = html_module.escape(t['en_name'])
    desc = html_module.escape(t['description'])
    count = len(t.get('papers', []))
    new_c = sum(1 for p in t.get('papers', []) if p.get('is_new', False))
    tid = t['id']
    
    ms_html = ''.join([
        f'<div class="milestone"><span class="milestone-year" style="color:{tc}">{m["year"]}</span><span class="milestone-text">{html_module.escape(m["text"])}</span></div>'
        for m in t.get('milestones', [])[:4]
    ])
    
    # Get representative papers
    reps = sorted([p for p in t.get('papers', []) if p.get('year', 0) > 0], key=lambda x: x.get('year', 0), reverse=True)[:15]
    papers_html = ''
    for p in reps:
        title_short = html_module.escape(p['title'][:60] + ('...' if len(p['title']) > 60 else ''))
        new_badge = '<span class="p-new">NEW</span>' if p.get('is_new', False) else ''
        papers_html += f'<div class="paper-item"><span class="p-year">{p["year"]}</span><span class="p-title">{title_short}{new_badge}</span><span class="p-link"><a href="https://arxiv.org/pdf/{p["arxiv_id"]}" target="_blank">PDF</a> · <a href="https://arxiv.org/abs/{p["arxiv_id"]}" target="_blank">摘要</a></span></div>'
    
    parts.append(f'<div class="trend-card" style="border-left-color:{tc}" onclick="toggleTrend(this,\'{tid}\')">')
    new_c_html = f'<span class="trend-new">{new_c} 新</span>' if new_c else ''
    parts.append(f'<div class="trend-header"><div><div class="trend-name">{name}</div><div class="trend-en">{en}</div></div><div><span class="trend-count">{count} 篇</span>{new_c_html}</div></div>')
    parts.append(f'<div class="trend-desc">{desc}</div><div class="milestones">{ms_html}</div><div class="expand-hint">▼ 点击查看代表文献</div>')
    parts.append(f'<div class="trend-detail" id="trend-detail-{tid}"><h4 style="font-size:0.95em;margin-bottom:10px;">📚 代表文献（按年份倒序 · 🔴 最新）</h4><div class="paper-list">{papers_html}</div></div></div>')

parts.append('</div></div>')  # end trend section

# Library search (shared, shown in both)
parts.append('''<div class="library-section">
<h2 class="section-title" style="margin-bottom:15px;">🔍 完整文献库</h2>
<div class="search-box">
<input type="text" id="libSearch" placeholder="搜索标题、作者、技术关键词..." oninput="searchLib()">
<select id="libSd" onchange="searchLib()"><option value="">全部子领域</option>
''')
for sd, name in sd_names.items():
    parts.append(f'<option value="{sd}">{name}</option>')
parts.append('''</select>
<select id="libYear" onchange="searchLib()"><option value="">全部年份</option>
''')
for y in range(year_max, year_min - 1, -1):
    parts.append(f'<option value="{y}">{y}</option>')
parts.append('''</select>
<select id="libNew" onchange="searchLib()"><option value="">全部文献</option><option value="1">仅看最新(2025+)</option></select>
</div>
<div class="result-count" id="resultCount"></div>
<div style="overflow-x:auto;"><table class="lib-table" id="libTable"><thead><tr><th>arXiv ID</th><th>标题</th><th>年份</th><th>子领域</th><th>技术分类</th><th>操作</th></tr></thead><tbody id="libTbody"></tbody></table></div>
</div>
''')

parts.append('</div>')  # end container

# Footer
parts.append(f'<div class="footer"><p>📚 本网站仅提供论文索引与导航服务，所有 PDF 文件版权归作者及出版方所有</p><p>PDF 下载链接指向 <a href="https://arxiv.org" target="_blank">arXiv.org</a> 官方服务器 · 最后更新：{update_date} · 每周日自动更新</p><p style="margin-top:8px;">SpeechTech Hub · 语音技术文献库与发展趋势</p></div>')

# JavaScript
all_papers_json = json.dumps(all_papers, ensure_ascii=False)

parts.append(f'<script>')
parts.append(f'const allPapers = {all_papers_json};')
parts.append('''
function switchMainTab(tab) {
  document.querySelectorAll('.nav-tab').forEach(t => t.classList.remove('active'));
  document.querySelectorAll('.nav-tab').forEach(t => {
    if (t.getAttribute('onclick').includes(tab)) t.classList.add('active');
  });
  document.getElementById('section-subdomain').classList.toggle('hidden', tab !== 'subdomain');
  document.getElementById('section-trend').classList.toggle('hidden', tab !== 'trend');
  if (tab === 'subdomain') {
    var activeSd = document.querySelector('.sd-tab.active');
    if (activeSd) activeSd.scrollIntoView({behavior: 'smooth', block: 'nearest'});
  }
  window.scrollTo({top: 0, behavior: 'smooth'});
}

function switchSdTab(sd, color) {
  document.querySelectorAll('.sd-tab').forEach(function(t) {
    t.classList.remove('active');
    t.style.background = ''; t.style.color = ''; t.style.borderLeft = '';
  });
  document.querySelectorAll('.sd-content').forEach(function(c) { c.classList.add('hidden'); });
  var btn = document.querySelector('.sd-tab[data-sd="' + sd + '"]');
  if (btn) { btn.classList.add('active'); btn.style.background = color; btn.style.color = 'white'; btn.style.borderLeft = 'none'; }
  document.getElementById('sd-content-' + sd).classList.remove('hidden');
  // Hide all node details when switching subdomain
  document.querySelectorAll('.node-detail.active').forEach(function(d) { d.classList.remove('active'); });
}

function showNodeHover(el, id) {
  var detail = document.getElementById('node-detail-' + id);
  if (!detail) return;
  // Cancel any pending hide for this detail
  if (nodeHoverTimers[id]) { clearTimeout(nodeHoverTimers[id]); delete nodeHoverTimers[id]; }
  // Close other active details in same branch
  var parent = el.closest('.branch-card');
  if (parent) {
    parent.querySelectorAll('.node-detail.active').forEach(function(d) {
      if (d.id !== 'node-detail-' + id) d.classList.remove('active');
    });
  }
  detail.classList.add('active');
}

var nodeHoverTimers = {};
function hideNodeDetail(id) {
  nodeHoverTimers[id] = setTimeout(function() {
    var detail = document.getElementById('node-detail-' + id);
    if (detail) detail.classList.remove('active');
    delete nodeHoverTimers[id];
  }, 300); // 300ms delay allows user to move mouse into detail panel
}
function cancelHideNode(id) {
  if (nodeHoverTimers[id]) { clearTimeout(nodeHoverTimers[id]); delete nodeHoverTimers[id]; }
}

function toggleTrend(card, tid) {
  var detail = card.querySelector('.trend-detail');
  var hint = card.querySelector('.expand-hint');
  var isActive = detail.classList.contains('active');
  document.querySelectorAll('.trend-detail.active').forEach(d => d.classList.remove('active'));
  document.querySelectorAll('.expand-hint').forEach(h => h.textContent = '▼ 点击查看代表文献');
  if (!isActive) { detail.classList.add('active'); hint.textContent = '▲ 收起文献列表'; }
}

function searchLib() {
  var q = document.getElementById('libSearch').value.toLowerCase();
  var sd = document.getElementById('libSd').value;
  var year = document.getElementById('libYear').value;
  var onlyNew = document.getElementById('libNew').value === '1';
  var tbody = document.getElementById('libTbody');
  var sdNames = {speech_recognition: '语音识别', speech_synthesis: '语音合成', speaker_recognition: '说话人识别', sound_classification: '声音分类', sound_separation: '声音分离'};
  
  var filtered = allPapers.filter(function(p) {
    var matchQ = !q || (p.title && p.title.toLowerCase().includes(q)) || (p.authors && p.authors.toLowerCase().includes(q)) || (p.key_tech && p.key_tech.toLowerCase().includes(q));
    var matchSd = !sd || p.subdomain === sd;
    var matchYear = !year || String(p.year) === year;
    var matchNew = !onlyNew || p.is_new;
    return matchQ && matchSd && matchYear && matchNew;
  });
  
  document.getElementById('resultCount').textContent = '共找到 ' + filtered.length + ' 篇文献' + (onlyNew ? ' (仅最新2025+)' : '');
  
  tbody.innerHTML = filtered.slice(0, 50).map(function(p) {
    var title = p.title.length > 55 ? p.title.substring(0, 55) + '...' : p.title;
    var techTags = '';
    if (p.key_tech && p.key_tech !== 'General') {
      var parts = p.key_tech.split(';');
      techTags = parts.slice(0, 2).map(function(part) { var cat = part.split(':')[0].trim(); return '<span class="tech-tag">' + cat + '</span>'; }).join('');
    }
    var newBadge = p.is_new ? '<span class="new-tag-small">NEW</span>' : '';
    var newRow = p.is_new ? 'new-row' : '';
    var sdName = sdNames[p.subdomain] || p.subdomain;
    return '<tr class="' + newRow + '"><td><a href="https://arxiv.org/abs/' + p.arxiv_id + '" target="_blank" style="color:#667eea;text-decoration:none;font-family:monospace;font-size:12px;">' + p.arxiv_id + '</a></td><td class="lib-title">' + title + newBadge + '</td><td>' + (p.year || '-') + '</td><td>' + sdName + '</td><td class="lib-tech">' + techTags + '</td><td><a href="https://arxiv.org/pdf/' + p.arxiv_id + '" class="btn" target="_blank">PDF</a></td></tr>';
  }).join('');
  
  if (filtered.length === 0) tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;padding:30px;color:#888;">未找到匹配文献</td></tr>';
}

searchLib();
</script></body></html>
''')

# Save
output_path = os.path.join(base_dir, 'deploy', 'index.html')
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(''.join(parts))

size = os.path.getsize(output_path)
print(f"index.html generated: {output_path}")
print(f"Size: {size/1024:.1f} KB")
print(f"Subdomains: {len(subdomain_data)}")
for sd, data in subdomain_data.items():
    print(f"  {sd}: {len(data['branches'])} branches")
    total_branches = sum(len(b['timeline']) for b in data['branches'])
    print(f"    Total timeline nodes: {total_branches}")
