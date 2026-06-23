"""Decode ALL overflow temp files from MCP download-bytes into attachment files.
Handles both contentBytes (JSON) and rawResponse (MIME) formats."""
import json, base64, os, email
from email import policy

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('attachments', exist_ok=True)

TEMP_DIR = r'C:\Users\ceo\.claude\projects\C--Users-ceo\6bdbfa0c-71a0-4609-a1c2-3d13c4e8cf61\tool-results'

DOWNLOADS = [
    ('mcp-microsoft-365-download-bytes-1778768417705.txt', 'saima_diagnosis-and-solutions.docx'),
    ('mcp-microsoft-365-download-bytes-1778768420503.txt', 'naman_AI_Frameworks_and_Information_Science.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768422800.txt', 'harshit_Assignment_-_Harshit_Kumar.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768425248.txt', 'dia_Agentic_AI__taxonomy__ontologies-_Dia_Vats.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768427995.txt', 'yashika_Pager_on_Agentic_AI_-_Yashika_Verma.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768429790.txt', 'yashika_Pager_on_Axon_Networks_-_Yashika_Verma.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768431825.txt', 'devika_work.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768433203.txt', 'priyanshu_assignment.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768435112.txt', 'khushi_Homework1__Khushi_Garg.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768436572.txt', 'kailash_Taxonomy__specifically_in_AI_and_tech_.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768438587.txt', 'aditi_The_Agentic_AI_Landscape.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768440864.txt', 'vansh_Pager_Report.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768443301.txt', 'aditi_Axon_Networks.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768445595.txt', 'aditi_Ontologies.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768447726.txt', 'aditi_Taxonomy.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768449450.txt', 'touqeer_Strategic_Advisory_for_AXON_Networks_by_Touqeer_Hamdani.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768451384.txt', 'touqeer_Agentic_AI__Taxonomy___Ontology.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768453356.txt', 'daksh_DAKSH_GARG.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768454746.txt', 'kailash_feedback__security_aspects_.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768456536.txt', 'aadyant_Task_1.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768457794.txt', 'rahul_Rahul_Bijarnia.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768460488.txt', 'ankit_Taxonomy.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768462962.txt', 'ankit_Agentic_AI.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768465049.txt', 'ankit_Ontologies.pdf'),
    ('mcp-microsoft-365-download-bytes-1778768466540.txt', 'ananyaa_AI_landscape_Taxonomy_Ontology_Ananyaa_M.pdf'),
]

def extract_from_mime(raw_str, target_ext):
    raw_str = raw_str.replace('\\r\\n', '\r\n').replace('\\n', '\n').replace('\\t', '\t')
    msg = email.message_from_string(raw_str, policy=policy.default)
    for part in msg.walk():
        fn = part.get_filename()
        if fn and any(fn.lower().endswith(ext) for ext in ['.pdf', '.docx', '.doc']):
            payload = part.get_payload(decode=True)
            if payload:
                return payload
    return None

saved = 0
failed = 0

for temp_name, out_name in DOWNLOADS:
    temp_path = os.path.join(TEMP_DIR, temp_name)
    out_path = os.path.join('attachments', out_name)

    if os.path.exists(out_path):
        print(f"  SKIP (exists): {out_name}")
        continue

    try:
        with open(temp_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        raw = None
        if 'contentBytes' in data:
            raw = base64.b64decode(data['contentBytes'])
        elif 'rawResponse' in data:
            target_ext = os.path.splitext(out_name)[1].lower()
            raw = extract_from_mime(data['rawResponse'], target_ext)

        if raw:
            with open(out_path, 'wb') as f:
                f.write(raw)
            print(f"  OK: {out_name} ({len(raw):,} bytes)")
            saved += 1
        else:
            print(f"  ERROR: could not extract from {temp_name}")
            failed += 1
    except Exception as e:
        print(f"  ERROR: {out_name}: {e}")
        failed += 1

print(f"\nSaved: {saved}, Failed: {failed}")
print(f"Total in attachments/: {len(os.listdir('attachments'))}")
