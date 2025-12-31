import os
import glob

def count_paragraphs(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            # Simple paragraph counting: split by double newlines
            # Filter out empty strings
            paragraphs = [p for p in content.split('\n\n') if p.strip()]
            return len(paragraphs)
    except Exception as e:
        return -1

def check_translations():
    root_dir = 'src/content'
    english_files = []
    
    # Walk through directory
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            if filename.endswith('.tex') and not filename.endswith('-zh.tex'):
                # Skip language specific folders for now if they are just small notes
                if 'ocaml' in dirpath or 'reason' in dirpath or 'scala' in dirpath:
                    continue
                english_files.append(os.path.join(dirpath, filename))

    print(f"{'File':<60} | {'Eng Paras':<10} | {'Zh Paras':<10} | {'Diff':<10}")
    print("-" * 100)

    for eng_file in sorted(english_files):
        zh_file = eng_file.replace('.tex', '-zh.tex')
        
        eng_count = count_paragraphs(eng_file)
        
        if os.path.exists(zh_file):
            zh_count = count_paragraphs(zh_file)
            diff = abs(eng_count - zh_count)
            diff_percent = (diff / eng_count) * 100 if eng_count > 0 else 0
            
            flag = ""
            if diff_percent > 20:
                flag = "(!)"
            
            print(f"{os.path.basename(eng_file):<60} | {eng_count:<10} | {zh_count:<10} | {flag}")
        else:
            print(f"{os.path.basename(eng_file):<60} | {eng_count:<10} | {'MISSING':<10} | (!)")

if __name__ == "__main__":
    check_translations()
