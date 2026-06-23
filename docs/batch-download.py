"""
Batch download ALL missing email attachments via Microsoft Graph API.
Uses MSAL device code flow — authenticate once, download everything.

Usage: python batch-download.py
"""
import msal, requests, json, os, re, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('attachments', exist_ok=True)

CLIENT_ID = "14d82eec-204b-4c2f-b7e8-296a70dab67e"  # Microsoft Graph CLI
SCOPES = ["Mail.Read"]
AUTHORITY = "https://login.microsoftonline.com/common"
GRAPH = "https://graph.microsoft.com/v1.0"

def att_file(sender, name):
    s = re.sub(r'[^a-z0-9]','_', sender.lower().split()[0])
    n = re.sub(r'[^a-zA-Z0-9._-]','_', name)
    return f'{s}_{n}'

# All emails with attachments to download
EMAILS = [
    {"name":"Shubham Kumar","email":"kshubham04907@gmail.com",
     "attachments":["AI_Agentic_Landscape_OnePager (5).pdf"]},
    {"name":"Naman Anand","email":"naman.and08@gmail.com",
     "attachments":["Integrating Agentic AI and Data Science at Axon Networks.docx",
                     "AI Frameworks and Information Science.pdf"]},
    {"name":"Harshit Rana","email":"ranaharshit0503@gmail.com",
     "attachments":["Assignment - Harshit Kumar.pdf"]},
    {"name":"Vansh Singhal","email":"vanshsinghal0912@gmail.com",
     "attachments":["Pager Report.pdf"]},
    {"name":"Abhinav Chaudhary","email":"abhichaudhary256@gmail.com",
     "attachments":["Pager 1.pdf"]},
    {"name":"Dia Vats","email":"diavats06@gmail.com",
     "attachments":["Agentic AI, taxonomy, ontologies- Dia Vats.pdf"]},
    {"name":"Sanskriti","email":"sanskritijune02@gmail.com",
     "attachments":["1 pager Assignment 1.pdf"]},
    {"name":"Ankit Kumar Singh","email":"ankitsingh058622@gmail.com",
     "attachments":["Taxonomy.pdf","Agentic_AI.pdf","Ontologies.pdf"]},
    {"name":"Praveen Singh Kushwah","email":"pskushwah2611@gmail.com",
     "attachments":["One-Pagers.pdf"]},
    {"name":"Aryan Balhara","email":"aryanbalhara3700@gmail.com",
     "attachments":["three_one_pagers.pdf"]},
    {"name":"ADIL Islam","email":"aadilislam00@gmail.com",
     "attachments":["Agents_Taxonomy_Ontology_Pagers.docx","Axon_Networks_OnePager.docx"]},
    {"name":"Yashika Verma","email":"yashika.verma2405@gmail.com",
     "attachments":["Pager on Agentic AI - Yashika Verma.pdf","Pager on Axon Networks - Yashika Verma.pdf"]},
    {"name":"Devika Hooda","email":"devikaofficial775@gmail.com",
     "attachments":["work.pdf"]},
    {"name":"Aditi Mehta","email":"aditimehta307@gmail.com",
     "attachments":["Axon Networks.pdf","Ontologies.pdf","Taxonomy.pdf","The Agentic AI Landscape.pdf"]},
    {"name":"Touqeer Hamdani","email":"touqeer.hamdani@s.amity.edu",
     "attachments":["Strategic Advisory for AXON Networks by Touqeer Hamdani.pdf",
                     "Agentic AI, Taxonomy & Ontology.pdf"]},
    {"name":"Varshit Pratap","email":"mrvarshit001@gmail.com",
     "attachments":["Axon_Networks_Essay.docx","AI Agent Landscape.pdf"]},
    {"name":"Daksh Garg","email":"dgav3105@gmail.com",
     "attachments":["DAKSH GARG.pdf"]},
    {"name":"Kailash N. Prasad","email":"kailashnprasad@gmail.com",
     "attachments":["feedback (security aspects).pdf",
                     "Taxonomy (specifically in AI and tech).pdf",
                     "Ontologies (specifically in AI and tech).pdf",
                     "Agentic AI Landscape.pdf"]},
    {"name":"Aadyant Sood","email":"aadyant.sood@s.amity.edu",
     "attachments":["Task 1.pdf","Task 2.pdf"]},
    {"name":"Rahul Bijarnia","email":"rahulbijarnia007@gmail.com",
     "attachments":["Rahul_Bijarnia.pdf"]},
    {"name":"Jaivardhan Singh","email":"jaivardhansingh785@gmail.com",
     "attachments":["Final_Detailed_OnePagers_With_ZeroClaw.pdf"]},
    {"name":"Priyanshu Bhardwaj","email":"bpriyanshu57@gmail.com",
     "attachments":["assignment.pdf"]},
    {"name":"Khushi Garg","email":"khushigarg118@gmail.com",
     "attachments":["Homework1_ Khushi Garg.pdf"]},
    {"name":"Saima Afroz","email":"saimaafroz1405@gmail.com",
     "attachments":["diagnosis-and-solutions.docx"]},
    {"name":"Ananyaa M","email":"ananyaa.m@s.amity.edu",
     "attachments":["AI_landscape_Taxonomy_Ontology_Ananyaa_M.pdf"]},
]

def get_token():
    app = msal.PublicClientApplication(CLIENT_ID, authority=AUTHORITY)
    accounts = app.get_accounts()
    if accounts:
        result = app.acquire_token_silent(SCOPES, account=accounts[0])
        if result and "access_token" in result:
            print("Using cached token.")
            return result["access_token"]

    flow = app.initiate_device_flow(scopes=SCOPES)
    if "user_code" not in flow:
        print(f"Auth failed: {flow}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print(f"  Open: {flow['verification_uri']}")
    print(f"  Code: {flow['user_code']}")
    print(f"{'='*60}\n")

    result = app.acquire_token_by_device_flow(flow)
    if "access_token" not in result:
        print(f"Token error: {result.get('error_description', 'unknown')}")
        sys.exit(1)
    return result["access_token"]

def search_message(session, sender_email):
    url = f"{GRAPH}/me/messages"
    params = {
        "$search": f'"from:{sender_email}"',
        "$select": "id,subject,hasAttachments",
        "$top": 5
    }
    r = session.get(url, params=params)
    r.raise_for_status()
    msgs = r.json().get("value", [])
    return [m for m in msgs if m.get("hasAttachments")]

def get_attachments(session, msg_id):
    url = f"{GRAPH}/me/messages/{msg_id}/attachments"
    params = {"$select": "id,name,size,contentType"}
    r = session.get(url, params=params)
    r.raise_for_status()
    return r.json().get("value", [])

def download_attachment(session, msg_id, att_id):
    url = f"{GRAPH}/me/messages/{msg_id}/attachments/{att_id}/$value"
    r = session.get(url)
    r.raise_for_status()
    return r.content

def main():
    existing = set(os.listdir('attachments'))

    needed = []
    for em in EMAILS:
        for att_name in em["attachments"]:
            local = att_file(em["name"], att_name)
            if local not in existing:
                needed.append((em["name"], em["email"], att_name, local))

    if not needed:
        print("All files already downloaded!")
        return

    print(f"\n{len(needed)} files to download:\n")
    for name, email, att, local in needed:
        print(f"  {name}: {att} -> {local}")

    token = get_token()
    session = requests.Session()
    session.headers["Authorization"] = f"Bearer {token}"

    downloaded = 0
    failed = 0
    seen_emails = {}

    for name, email_addr, att_name, local_name in needed:
        print(f"\n[{name}] {att_name}...")

        if email_addr not in seen_emails:
            msgs = search_message(session, email_addr)
            seen_emails[email_addr] = msgs

        msgs = seen_emails[email_addr]
        saved = False

        for msg in msgs:
            atts = get_attachments(session, msg["id"])
            for att in atts:
                if att["name"] == att_name:
                    try:
                        data = download_attachment(session, msg["id"], att["id"])
                        out_path = os.path.join('attachments', local_name)
                        with open(out_path, 'wb') as f:
                            f.write(data)
                        print(f"  Saved: {local_name} ({len(data)} bytes)")
                        downloaded += 1
                        saved = True
                        break
                    except Exception as e:
                        print(f"  Download error: {e}")
                        failed += 1
                        saved = True
                        break
            if saved:
                break

        if not saved:
            print(f"  NOT FOUND in any message")
            failed += 1

    print(f"\n{'='*40}")
    print(f"Downloaded: {downloaded}")
    print(f"Failed: {failed}")
    print(f"Total in attachments/: {len(os.listdir('attachments'))}")

if __name__ == "__main__":
    main()
