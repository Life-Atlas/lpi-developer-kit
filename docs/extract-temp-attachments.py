"""Extract DOCX attachments from MCP overflow temp files (MIME format)."""
import json, base64, os, email
from email import policy

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('attachments', exist_ok=True)

TEMP_FILES = {
    # Varshit's Axon_Networks_Essay.docx
    r'C:\Users\ceo\.claude\projects\C--Users-ceo\6bdbfa0c-71a0-4609-a1c2-3d13c4e8cf61\tool-results\mcp-microsoft-365-download-bytes-1778765390730.txt': 'varshit',
    # Adil's Axon_Networks_OnePager.docx
    r'C:\Users\ceo\.claude\projects\C--Users-ceo\6bdbfa0c-71a0-4609-a1c2-3d13c4e8cf61\tool-results\mcp-microsoft-365-download-bytes-1778765395306.txt': 'adil',
}

for temp_path, sender_prefix in TEMP_FILES.items():
    print(f"\nProcessing {sender_prefix}...")
    try:
        with open(temp_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        raw = data.get('rawResponse', '')
        # Unescape \r\n
        raw = raw.replace('\\r\\n', '\r\n').replace('\\n', '\n').replace('\\t', '\t')

        msg = email.message_from_string(raw, policy=policy.default)

        for part in msg.walk():
            fn = part.get_filename()
            if fn and (fn.endswith('.pdf') or fn.endswith('.docx') or fn.endswith('.doc')):
                payload = part.get_payload(decode=True)
                if payload:
                    import re
                    safe_name = re.sub(r'[^a-zA-Z0-9._-]', '_', fn)
                    out_name = f"{sender_prefix}_{safe_name}"
                    out_path = os.path.join('attachments', out_name)
                    with open(out_path, 'wb') as out:
                        out.write(payload)
                    print(f"  Saved: {out_name} ({len(payload)} bytes)")
    except Exception as e:
        print(f"  ERROR: {e}")

print("\nDone.")
