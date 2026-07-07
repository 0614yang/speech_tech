def main(ctx=None):
    import os
    script_path = r'C:\Users\chend\Documents\kimi\workspace\research\speech_tech\build_full_site.py'
    with open(script_path, 'r', encoding='utf-8') as f:
        code = f.read()
    namespace = {}
    exec(code, namespace)
    output_path = r'C:\Users\chend\Documents\kimi\workspace\research\speech_tech\deploy\index.html'
    if os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"SUCCESS: {output_path}")
        print(f"Size: {size / 1024:.1f} KB")
    else:
        print("ERROR: File not found")
