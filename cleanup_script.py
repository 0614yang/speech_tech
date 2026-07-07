import os, json

base_dir = r"C:\Users\chend\Documents\kimi\workspace\research\speech_tech"

speaker_bad_ids = [
    "2606.24781", "2606.24655", "2606.24619", "2606.24453", "2606.24420",
    "2606.24416", "2606.24414", "2606.24311", "2606.24124", "2606.24112",
    "2606.23989", "2606.23913", "2606.23404", "2606.23175", "2606.22992",
    "2606.22883", "2606.13109", "2606.10853",
    "2505.18273", "2507.03887", "2601.02914", "2604.01760", "2605.31530",
    "2606.03455", "2606.09098", "2606.09962", "2606.15968", "2606.23335"
]

tts_bad_ids = [
    "2606.21340", "2606.18856", "2606.22473", "2606.22274", "2606.18466",
    "2606.13464", "2606.12199", "2606.09366", "2606.01905", "2605.16545",
    "2605.14766", "2605.14340", "2605.05927", "2604.26514", "2606.08379",
    "2401.08281", "2402.01831", "2402.05755", "2503.08638", "2504.18425",
    "2504.19062", "2505.10793", "2507.16632", "2507.21150", "2502.04230"
]

asr_remove = ["2507.18446"]

def remove_papers(domain, remove_ids):
    dir_path = os.path.join(base_dir, "papers", domain)
    metadata_file = os.path.join(base_dir, "metadata", f"{domain}_papers.json")
    
    removed_files = 0
    for arxiv_id in remove_ids:
        for filename in [f"{arxiv_id}.pdf", f"{arxiv_id.replace('.', '_')}.pdf"]:
            filepath = os.path.join(dir_path, filename)
            if os.path.exists(filepath):
                os.remove(filepath)
                removed_files += 1
                break
    
    # Update metadata
    with open(metadata_file, 'r', encoding='utf-8') as f:
        meta = json.load(f)
    
    new_meta = []
    for p in meta:
        arxiv_id = p.get('arxiv_id', '')
        if not arxiv_id and p.get('url', ''):
            import re
            m = re.search(r'arxiv\.org/abs/(\d+\.\d+)', p.get('url', ''))
            if m:
                arxiv_id = m.group(1)
        if arxiv_id not in remove_ids:
            new_meta.append(p)
    
    with open(metadata_file, 'w', encoding='utf-8') as f:
        json.dump(new_meta, f, indent=2, ensure_ascii=False)
    
    remaining = len([f for f in os.listdir(dir_path) if f.endswith('.pdf')])
    print(f"  【{domain}】 Removed {removed_files} files, remaining: {remaining}, meta: {len(new_meta)}")

remove_papers("speaker_recognition", speaker_bad_ids)
remove_papers("speech_synthesis", tts_bad_ids)
remove_papers("speech_recognition", asr_remove)
