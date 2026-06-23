import subprocess, json, os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)))

MISSING = [465,467,468,469,470,471,473,477,478,480,482,485,487,489,491,492,499,500]
REPO = "Life-Atlas/lpi-developer-kit"
EXTS = {'.md','.py','.txt','.toml','.cfg','.yml','.yaml','.json','.env','.csv'}

with open('pr-content.json','r',encoding='utf-8') as f:
    data = json.load(f)

for pr in MISSING:
    print(f"Extracting PR #{pr}...")
    try:
        result = subprocess.run(
            ['gh','pr','diff',str(pr),'--repo',REPO],
            capture_output=True, text=True, timeout=30, encoding='utf-8', errors='replace'
        )
        if result.returncode != 0:
            print(f"  ERROR: {result.stderr[:100]}")
            continue

        diff = result.stdout
        files = {}
        current_file = None
        current_lines = []

        for line in diff.split('\n'):
            if line.startswith('diff --git'):
                if current_file and current_lines:
                    files[current_file] = '\n'.join(current_lines)
                m = re.search(r'b/(submissions/.+)', line)
                if m:
                    path = m.group(1)
                    ext = os.path.splitext(path)[1].lower()
                    if ext in EXTS:
                        current_file = path
                        current_lines = []
                    else:
                        current_file = None
                        current_lines = []
                else:
                    current_file = None
                    current_lines = []
            elif current_file and line.startswith('+') and not line.startswith('+++'):
                current_lines.append(line[1:])

        if current_file and current_lines:
            files[current_file] = '\n'.join(current_lines)

        if files:
            data[str(pr)] = files
            print(f"  Got {len(files)} files: {list(files.keys())}")
        else:
            data[str(pr)] = {"error": "no submission files found in diff"}
            print(f"  No submission files found")
    except Exception as e:
        print(f"  EXCEPTION: {e}")
        data[str(pr)] = {"error": str(e)}

with open('pr-content.json','w',encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\nDone. pr-content.json now has {len(data)} PRs")
