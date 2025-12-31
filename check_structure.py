import os
import re

def get_headers(filepath):
    headers = []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                match = re.match(r'\\(section|subsection)\{([^}]+)\}', line.strip())
                if match:
                    headers.append((match.group(1), match.group(2)))
    except Exception as e:
        return []
    return headers

def check_structure():
    root_dir = 'src/content'
    english_files = []
    
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            if filename.endswith('.tex') and not filename.endswith('-zh.tex'):
                if 'ocaml' in dirpath or 'reason' in dirpath or 'scala' in dirpath:
                    continue
                english_files.append(os.path.join(dirpath, filename))

    print(f"{'File':<50} | {'Eng Secs':<8} | {'Zh Secs':<8} | {'Status'}")
    print("-" * 90)

    for eng_file in sorted(english_files):
        zh_file = eng_file.replace('.tex', '-zh.tex')
        
        if os.path.exists(zh_file):
            eng_headers = get_headers(eng_file)
            zh_headers = get_headers(zh_file)
            
            eng_count = len(eng_headers)
            zh_count = len(zh_headers)
            
            status = "OK"
            if eng_count != zh_count:
                status = "MISMATCH"
            
            print(f"{os.path.basename(eng_file):<50} | {eng_count:<8} | {zh_count:<8} | {status}")
            
            if status == "MISMATCH":
                print(f"  English headers: {[h[1] for h in eng_headers]}")
                print(f"  Chinese headers: {[h[1] for h in zh_headers]}")
        else:
            print(f"{os.path.basename(eng_file):<50} | {'?':<8} | {'MISSING':<8} | MISSING")

if __name__ == "__main__":
    check_structure()
