"""Decode MCP download-bytes overflow temp files into attachment files."""
import json, base64, os, email
from email import policy

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('attachments', exist_ok=True)

DOWNLOADS = [
    # (temp_file_path, output_filename)
    # Kailash - Ontologies PDF
    (r'C:\Users\ceo\.claude\projects\C--Users-ceo\6bdbfa0c-71a0-4609-a1c2-3d13c4e8cf61\tool-results\mcp-microsoft-365-download-bytes-1778766437329.txt',
     'kailash_Ontologies__specifically_in_AI_and_tech_.pdf'),
    # Kailash - Agentic AI Landscape PDF
    (r'C:\Users\ceo\.claude\projects\C--Users-ceo\6bdbfa0c-71a0-4609-a1c2-3d13c4e8cf61\tool-results\mcp-microsoft-365-download-bytes-1778766439684.txt',
     'kailash_Agentic_AI_Landscape.pdf'),
]

for temp_path, out_name in DOWNLOADS:
    print(f"Processing: {out_name}")
    try:
        with open(temp_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        out_path = os.path.join('attachments', out_name)

        if 'contentBytes' in data:
            raw = base64.b64decode(data['contentBytes'])
            with open(out_path, 'wb') as f:
                f.write(raw)
            print(f"  Saved (contentBytes): {len(raw)} bytes")
        elif 'rawResponse' in data:
            raw_str = data['rawResponse'].replace('\\r\\n', '\r\n').replace('\\n', '\n').replace('\\t', '\t')
            msg = email.message_from_string(raw_str, policy=policy.default)
            for part in msg.walk():
                fn = part.get_filename()
                if fn:
                    payload = part.get_payload(decode=True)
                    if payload:
                        with open(out_path, 'wb') as f:
                            f.write(payload)
                        print(f"  Saved (MIME extract): {len(payload)} bytes")
                        break
        else:
            print(f"  ERROR: Unknown format")
    except Exception as e:
        print(f"  ERROR: {e}")

print("\nDone.")
