import json, html, os, mammoth, base64, io

os.chdir(os.path.dirname(os.path.abspath(__file__)))

with open('pr-content.json', 'r', encoding='utf-8') as f:
    pr_content = json.load(f)

def att_file(sender, name):
    import re
    s = re.sub(r'[^a-z0-9]','_', sender.lower().split()[0])
    n = re.sub(r'[^a-zA-Z0-9._-]','_', name)
    return f'{s}_{n}'

def embed_attachment(local_file):
    path = os.path.join('attachments', local_file)
    if not os.path.exists(path):
        return None, 'missing'
    ext = os.path.splitext(local_file)[1].lower()
    if ext == '.pdf':
        with open(path, 'rb') as f:
            b64 = base64.b64encode(f.read()).decode()
        return f'<embed src="data:application/pdf;base64,{b64}" type="application/pdf" style="width:100%;height:700px;border:none">', 'pdf'
    if ext == '.docx':
        try:
            with open(path, 'rb') as f:
                result = mammoth.convert_to_html(f)
            return f'<div style="background:#fff;color:#1a1a1a;padding:16px;border-radius:4px;font-family:serif;font-size:14px;line-height:1.6;max-height:700px;overflow:auto">{result.value}</div>', 'docx'
        except Exception:
            try:
                from docx import Document
                doc = Document(path)
                paras = ''.join(f'<p>{html.escape(p.text)}</p>' for p in doc.paragraphs if p.text.strip())
                if paras:
                    return f'<div style="background:#fff;color:#1a1a1a;padding:16px;border-radius:4px;font-family:serif;font-size:14px;line-height:1.6;max-height:700px;overflow:auto">{paras}</div>', 'docx'
            except Exception:
                pass
            with open(path, 'rb') as f:
                b64 = base64.b64encode(f.read()).decode()
            return f'<p style="color:#f59e0b">DOCX could not render inline — <a href="data:application/vnd.openxmlformats-officedocument.wordprocessingml.document;base64,{b64}" download="{local_file}" style="color:#60a5fa">Download file</a></p>', 'docx-fallback'
    return None, 'unknown'

emails_data = [
    {"name":"Kailash N. Prasad","email":"kailashnprasad@gmail.com","time":"May 14, 19:47",
     "subject":"1 pager on Axon networks",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"axon.pdf","size":"102KB"}],"isNew":True},
    {"name":"Khushi Garg","email":"khushigarg118@gmail.com","time":"May 14, 16:00",
     "subject":"Submission of homework2",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Homework 2_ Khushi Garg.pdf","size":"62KB"}],"isNew":True},
    {"name":"Sania Gurung","email":"saniagurung5452@gmail.com","time":"May 14, 13:35",
     "subject":"One pager-Homework Sania Gurung",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"AI_Agentic_Landscape_Sania.pdf","size":"8KB"}],"isNew":True},
    {"name":"Yash Maheshwari","email":"iamyashmaheshwari@gmail.com","time":"May 14, 13:32",
     "subject":"Submission of assigned tasks",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Data scientist team structure solution.pdf","size":"142KB"},{"name":"enterprise-ai-concepts.pdf","size":"93KB"}],"isNew":True},
    {"name":"Shubham Kumar","email":"kshubham04907@gmail.com","time":"May 14, 12:50",
     "subject":"Assignment Submission — AI Agentic Landscape: Taxonomy & Ontologies",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"AI_Agentic_Landscape_OnePager (5).pdf","size":"8KB"}]},
    {"name":"Naman Anand","email":"naman.and08@gmail.com","time":"May 14, 12:34",
     "subject":"1 Pager on Axon Technology",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Integrating Agentic AI and Data Science at Axon Networks.docx","size":"19KB"}]},
    {"name":"Harshit Rana","email":"ranaharshit0503@gmail.com","time":"May 14, 11:49",
     "subject":"Internship Assignment - 1 Pagers | Harshit Kumar",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Assignment - Harshit Kumar.pdf","size":"75KB"}]},
    {"name":"Vansh Singhal","email":"vanshsinghal0912@gmail.com","time":"May 14, 11:36",
     "subject":"Pager Submission",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Pager Report.pdf","size":"276KB"}]},
    {"name":"Abhinav Chaudhary","email":"abhichaudhary256@gmail.com","time":"May 14, 10:06",
     "subject":"Submission of One-Pagers- Abhinav Chaudhary",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Pager 1.pdf","size":"611KB"}]},
    {"name":"Dia Vats","email":"diavats06@gmail.com","time":"May 14, 08:21",
     "subject":"Assignment on Agentic AI, taxonomy, ontology",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Agentic AI, taxonomy, ontologies- Dia Vats.pdf","size":"68KB"}]},
    {"name":"Sanskriti","email":"sanskritijune02@gmail.com","time":"May 14, 08:01",
     "subject":"Submission of 1 Pager Assignment",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"1 pager Assignment 1.pdf","size":"56KB"}]},
    {"name":"Ankit Kumar Singh","email":"ankitsingh058622@gmail.com","time":"May 14, 07:25",
     "subject":"Submission of three -1 pagers on pros and cons of Agentic AI, Taxonomy, Ontologies",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Taxonomy.pdf","size":"260KB"},{"name":"Agentic_AI.pdf","size":"250KB"},{"name":"Ontologies.pdf","size":"261KB"}]},
    {"name":"Praveen Singh Kushwah","email":"pskushwah2611@gmail.com","time":"May 14, 06:52",
     "subject":"Assignment Submission (3-One pagers on Agentic AI, Taxonomy and Ontology)",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"One-Pagers.pdf","size":"7KB"}]},
    {"name":"Aryan Balhara","email":"aryanbalhara3700@gmail.com","time":"May 14, 06:27",
     "subject":"One Pager",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"three_one_pagers.pdf","size":"6KB"}]},
    {"name":"ADIL Islam","email":"aadilislam00@gmail.com","time":"May 14, 06:03",
     "subject":"One Pagers on agentic ai and axom networks",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Agents_Taxonomy_Ontology_Pagers.docx","size":"29KB"},{"name":"Axon_Networks_OnePager.docx","size":"20KB"}]},
    {"name":"Yashika Verma","email":"yashika.verma2405@gmail.com","time":"May 14, 06:00",
     "subject":"Yashika Verma - One pager on Agentic AI and Axon Networks",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Pager on Agentic AI - Yashika Verma.pdf","size":"65KB"},{"name":"Pager on Axon Networks - Yashika Verma.pdf","size":"59KB"}]},
    {"name":"Devika Hooda","email":"devikaofficial775@gmail.com","time":"May 14, 05:51",
     "subject":"Devika work , One Pagers",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"work.pdf","size":"82KB"}]},
    {"name":"Aditi Mehta","email":"aditimehta307@gmail.com","time":"May 13, 20:07",
     "subject":"1 - Pagers Task Submission - Aditi Mehta",
     "body":"This is my submission for this week's task.",
     "attachments":[{"name":"Axon Networks.pdf","size":"94KB"},{"name":"Ontologies.pdf","size":"89KB"},{"name":"Taxonomy.pdf","size":"93KB"},{"name":"The Agentic AI Landscape.pdf","size":"63KB"}]},
    {"name":"Touqeer Hamdani","email":"touqeer.hamdani@s.amity.edu","time":"May 13, 19:28",
     "subject":"1 Pagers on Agentic AI, Taxonomy and Ontology, also the Strategic Advise for Axon Networks",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Strategic Advisory for AXON Networks by Touqeer Hamdani.pdf","size":"88KB"},{"name":"Agentic AI, Taxonomy & Ontology.pdf","size":"133KB"}]},
    {"name":"Varshit Pratap","email":"mrvarshit001@gmail.com","time":"May 13, 19:14",
     "subject":"Submission of Tasks",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Axon_Networks_Essay.docx","size":"11KB"},{"name":"AI Agent Landscape.pdf","size":"344KB"}]},
    {"name":"Daksh Garg","email":"dgav3105@gmail.com","time":"May 13, 18:09",
     "subject":"Submission of Detailed Document on Agentic AI, Taxonomy, and Ontology",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"DAKSH GARG.pdf","size":"217KB"}]},
    {"name":"Kailash N. Prasad","email":"kailashnprasad@gmail.com","time":"May 13, 16:56",
     "subject":"Feedback of the client side security aspects of lifeatlas portal",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"feedback (security aspects).pdf","size":"884KB"}]},
    {"name":"Aadyant Sood","email":"aadyant.sood@s.amity.edu","time":"May 13, 16:43",
     "subject":"Task 1 and Task 2 Submission",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Task 1.pdf","size":"95KB"},{"name":"Task 2.pdf","size":"46KB"}]},
    {"name":"Rahul Bijarnia","email":"rahulbijarnia007@gmail.com","time":"May 13, 16:25",
     "subject":"Submission of first homework",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Rahul_Bijarnia.pdf","size":"217KB"}]},
    {"name":"Jaivardhan Singh","email":"jaivardhansingh785@gmail.com","time":"May 13, 14:52",
     "subject":"One-Pagers as asked",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Final_Detailed_OnePagers_With_ZeroClaw.pdf","size":"10KB"}]},
    {"name":"Priyanshu Bhardwaj","email":"bpriyanshu57@gmail.com","time":"May 13, 13:44",
     "subject":"1 pager assignment submission",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"assignment.pdf","size":"73KB"}]},
    {"name":"Khushi Garg","email":"khushigarg118@gmail.com","time":"May 13, 12:28",
     "subject":"Submission of HomeWork 1",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Homework1_ Khushi Garg.pdf","size":"85KB"}]},
    {"name":"Saima Afroz","email":"saimaafroz1405@gmail.com","time":"May 13, 11:00",
     "subject":"Report on Fixing Our Data Science Team Structure",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"diagnosis-and-solutions.docx","size":"25KB"}]},
    {"name":"Ananyaa M","email":"ananyaa.m@s.amity.edu","time":"May 13, 09:42",
     "subject":"Submission of one-pager document",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"AI_landscape_Taxonomy_Ontology_Ananyaa_M.pdf","size":"447KB"}]},
    {"name":"Naman Anand","email":"naman.and08@gmail.com","time":"May 13, 08:46",
     "subject":"Fwd: AI Frameworks and Information Science",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"AI Frameworks and Information Science.pdf","size":"88KB"}]},
    {"name":"Kailash N. Prasad","email":"kailashnprasad@gmail.com","time":"May 13, 08:05",
     "subject":"1 page document on Agentic AI landscape, Ontologies, Taxonomies",
     "body":"(Attachment only — no body text)",
     "attachments":[{"name":"Taxonomy (specifically in AI and tech).pdf","size":"58KB"},{"name":"Ontologies (specifically in AI and tech).pdf","size":"52KB"},{"name":"Agentic AI Landscape.pdf","size":"56KB"}]},
]

interns_data = [
    {"name":"Dia Vats","key":"dia-vats","author":"Diavats","l5_pr":534,"l6_pr":537,"prevL5":None,"prevL6":None,"flags":[],"isNew":True},
    {"name":"Ankit Kumar Singh","key":"ankit-kumar-singh","author":"ankitsinghh007","l5_pr":535,"l6_pr":536,"prevL5":None,"prevL6":None,"flags":[],"isNew":True},
    {"name":"Jahanvi Gupta","key":"jahanvi-gupta","author":"Jahanvi3005","l5_pr":532,"l6_pr":532,"prevL5":None,"prevL6":None,"flags":["combined PR"],"isNew":True},
    {"name":"Saima Afroz","key":"saima-afroz","author":"Saima1405","l5_pr":527,"l6_pr":527,"prevL5":None,"prevL6":None,"flags":["combined PR"],"isNew":True},
    {"name":"Touqeer Hamdani","key":"touqeer-hamdani","author":"TouqeerHamdani","l5_pr":518,"l6_pr":519,"prevL5":None,"prevL6":None,"flags":[],"isNew":True},
    {"name":"Lavanya Parashar","key":"lavanya-parashar","author":"Lavanya-Parashar","l5_pr":516,"l6_pr":517,"prevL5":None,"prevL6":None,"flags":[],"isNew":True},
    {"name":"Priyanshu Bhardwaj","key":"priyanshu-bhardwaj","author":"PriyanshuBHardwaj20","l5_pr":515,"l6_pr":515,"prevL5":None,"prevL6":None,"flags":["combined PR"],"isNew":True},
    {"name":"Sanskriti","key":"sanskriti","author":"smiling-sanskriti","l5_pr":539,"l6_pr":539,"prevL5":None,"prevL6":None,"flags":["AI-gen suspected: COPY_PASTE_CODE.md in root","combined PR"],"isNew":True},
    {"name":"Vansh Singhal","key":"vansh-singhal","author":"vansh09-singhal","l5_pr":530,"l6_pr":530,"prevL5":58,"prevL6":None,"flags":["resubmission","cross-copy suspected"],"isNew":False},
    {"name":"Praveen Singh","key":"praveen-singh","author":"praveen-singh-007","l5_pr":524,"l6_pr":524,"prevL5":55,"prevL6":60,"flags":["resubmission","similarity with Aryan"],"isNew":False},
    {"name":"Daksh Garg","key":"daksh-garg","author":"thedgarg31","l5_pr":509,"l6_pr":509,"prevL5":25,"prevL6":15,"flags":["REDO — previous fabricated data"],"isNew":False},
    {"name":"Kailash N. Prasad","key":"kailash-narayana-prasad","author":"KailashNp","l5_pr":506,"l6_pr":507,"prevL5":48,"prevL6":0,"flags":["resubmission"],"isNew":False},
    {"name":"Srishti Gusain","key":"srishti-gusain","author":"srishtigusainn","l5_pr":None,"l6_pr":533,"prevL5":42,"prevL6":None,"flags":["scrum lead"],"isNew":False},
    {"name":"Yashika Verma","key":"yashika-verma","author":"yayyyyshi","l5_pr":None,"l6_pr":523,"prevL5":58,"prevL6":None,"flags":[],"isNew":False},
    {"name":"Abhinav Chaudhary","key":"abhinav-chaudhary","author":"abhichaudhary256-sudo","l5_pr":None,"l6_pr":522,"prevL5":92,"prevL6":None,"flags":[],"isNew":False},
    {"name":"Yash Maheshwari","key":"yash-maheshwari","author":"yashm0910","l5_pr":None,"l6_pr":510,"prevL5":70,"prevL6":None,"flags":[],"isNew":False},
    {"name":"Khushi Garg","key":"khushi-garg","author":"g-khushi","l5_pr":None,"l6_pr":502,"prevL5":None,"prevL6":15,"flags":["prev L6 was wrong path"],"isNew":False},
    {"name":"Aadyant Sood","key":"aadyant-sood","author":"Aadyant-7","l5_pr":None,"l6_pr":None,"prevL5":62,"prevL6":68,"flags":[],"isNew":False},
    # --- ALREADY SCORED (R1) — included for master view ---
    {"name":"Harshit Kumar","key":"harshit-kumar","author":"harshitkumar-it21","l5_pr":470,"l6_pr":473,"prevL5":85,"prevL6":90,"flags":["R1 scored"],"isNew":False},
    {"name":"Jaivardhan Singh","key":"jaivardhan-singh","author":"Jaivardhan2612","l5_pr":485,"l6_pr":485,"prevL5":95,"prevL6":68,"flags":["R1 scored","CRED LEAK: .env+secrets.toml -20"],"isNew":False},
    {"name":"Shourya Solanki","key":"shourya-solanki","author":"shourya6","l5_pr":478,"l6_pr":489,"prevL5":72,"prevL6":85,"flags":["R1 scored"],"isNew":False},
    {"name":"Devika Hooda","key":"devika-hooda","author":"devikahooda12","l5_pr":480,"l6_pr":500,"prevL5":60,"prevL6":72,"flags":["R1 scored"],"isNew":False},
    {"name":"Aryan","key":"aryan","author":"AryanBalhara7","l5_pr":487,"l6_pr":487,"prevL5":57,"prevL6":58,"flags":["R1 scored","similarity flag #488"],"isNew":False},
    {"name":"Varshit Pratap Singh","key":"varshit-pratap-singh-bhadauria","author":"VarshitPratap","l5_pr":467,"l6_pr":477,"prevL5":45,"prevL6":52,"flags":["R1 scored","ChatGPT text in README"],"isNew":False},
    {"name":"Ananyaa M","key":"ananyaa-m","author":"ananyaa-m","l5_pr":465,"l6_pr":499,"prevL5":None,"prevL6":75,"flags":["R1 scored","L5 still pending"],"isNew":False},
    {"name":"Naman Anand","key":"naman-anand","author":"Naman-anand08","l5_pr":None,"l6_pr":491,"prevL5":None,"prevL6":82,"flags":["R1 scored"],"isNew":False},
    {"name":"Anupaul Saikia","key":"anupaul-saikia","author":"Anupaul09","l5_pr":492,"l6_pr":None,"prevL5":52,"prevL6":None,"flags":["R1 scored","L6 not submitted"],"isNew":False},
    {"name":"Abhishek Sharma","key":"abhishek-sharma","author":"abhishek-sharma93","l5_pr":None,"l6_pr":None,"prevL5":38,"prevL6":0,"flags":["R1 scored","CRED LEAK: .env with real Neo4j creds"],"isNew":False},
    {"name":"Rahul Bijarnia","key":"rahul-bijarnia","author":"rahulbijarnia007","l5_pr":None,"l6_pr":482,"prevL5":None,"prevL6":5,"flags":["R1 scored","Flask hello world only"],"isNew":False},
    {"name":"Sania Gurung","key":"sania-gurung","author":"saniagurung","l5_pr":469,"l6_pr":None,"prevL5":None,"prevL6":None,"flags":["L6 not submitted"],"isNew":False},
    {"name":"Shubham Kumar","key":"shubham-kumar","author":"shubham-kumar","l5_pr":468,"l6_pr":471,"prevL5":None,"prevL6":None,"flags":["First to complete both","pending scoring"],"isNew":False},
]

REPO = 'https://github.com/Life-Atlas/lpi-developer-kit/pull'
OUTLOOK = 'https://outlook.office365.com/mail/search/from%3A'
DEADLINE_PR = 501  # PRs <= 501 are on-time (before May 12), >= 502 are delayed

def esc(s):
    return html.escape(str(s)) if s else ''

def render_file_content(pr_num, pr_data):
    if not pr_data or isinstance(pr_data, dict) and 'error' in pr_data:
        return '<p style="color:#8b949e">No content extracted</p>'
    out = ''
    for path, content in pr_data.items():
        fname = path.split('/')[-1]
        lang = 'python' if fname.endswith('.py') else 'markdown' if fname.endswith('.md') else ''
        out += f'<details style="margin:4px 0"><summary style="cursor:pointer;color:#58a6ff;font-size:12px">{esc(path)}</summary>'
        out += f'<pre style="background:#0d1117;border:1px solid #21262d;border-radius:4px;padding:8px;font-size:11px;max-height:400px;overflow:auto;white-space:pre-wrap">{esc(content)}</pre></details>'
    return out

# Build HTML
h = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>LPI Scoring Dashboard — Full Content</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:#0d1117;color:#c9d1d9;padding:16px}
h1{color:#58a6ff;margin-bottom:4px}
.sub{color:#8b949e;margin-bottom:16px;font-size:13px}
.tabs{display:flex;gap:6px;margin-bottom:16px}
.tab{padding:6px 14px;border-radius:6px;cursor:pointer;background:#21262d;color:#c9d1d9;border:1px solid #30363d;font-size:13px}
.tab.active{background:#1f6feb;color:#fff;border-color:#1f6feb}
.panel{display:none}.panel.active{display:block}
.card{background:#161b22;border:1px solid #30363d;border-radius:8px;margin-bottom:10px;overflow:hidden}
.card-hdr{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;cursor:pointer}
.card-hdr:hover{background:#1c2128}
.card-name{font-weight:600;color:#f0f6fc}
.card-body{display:none;padding:14px;border-top:1px solid #30363d}
.card-body.open{display:block}
.badge{font-size:11px;padding:2px 8px;border-radius:10px;margin-left:6px}
.b-green{background:#238636;color:#fff}
.b-yellow{background:#d29922;color:#000}
.b-red{background:#da3633;color:#fff}
.pr-link{display:inline-block;padding:3px 8px;margin:2px;background:#21262d;border-radius:4px;color:#58a6ff;text-decoration:none;font-size:12px}
.pr-link:hover{background:#30363d}
.flag{color:#f85149;font-size:12px;display:block;margin:2px 0}
.rubric-item{display:flex;align-items:center;gap:6px;padding:3px 0;font-size:12px}
.rubric-item input{accent-color:#238636}
.pts{color:#d29922;font-weight:600;min-width:28px}
.score-total{font-size:16px;font-weight:bold;color:#58a6ff;margin:6px 0}
.comment-box{width:100%;background:#0d1117;border:1px solid #30363d;border-radius:4px;color:#c9d1d9;padding:6px;margin:6px 0;font-size:12px;resize:vertical;min-height:50px}
.btn{padding:6px 14px;border-radius:6px;border:none;cursor:pointer;font-size:12px;font-weight:600}
.btn-g{background:#238636;color:#fff}.btn-g:hover{background:#2ea043}
.btn-b{background:#1f6feb;color:#fff}
.email-card{background:#161b22;border:1px solid #30363d;border-radius:8px;margin-bottom:8px;overflow:hidden}
.email-hdr{padding:10px 14px;cursor:pointer;display:flex;justify-content:space-between}
.email-hdr:hover{background:#1c2128}
.email-body{display:none;padding:14px;border-top:1px solid #30363d}
.email-body.open{display:block}
.att{display:inline-block;padding:2px 8px;margin:2px;background:#21262d;border-radius:4px;color:#8b949e;font-size:11px}
.filter-bar{display:flex;gap:6px;margin-bottom:12px;flex-wrap:wrap}
.fbtn{padding:3px 10px;border-radius:10px;cursor:pointer;background:#21262d;color:#8b949e;border:1px solid #30363d;font-size:11px}
.fbtn.active{background:#1f6feb;color:#fff;border-color:#1f6feb}
details summary{cursor:pointer;color:#58a6ff;font-size:12px}
.section-label{font-weight:600;color:#f0f6fc;margin:8px 0 4px}
.prev-score{color:#8b949e;font-size:12px;margin-left:8px}
.timing{font-size:10px;padding:1px 7px;border-radius:8px;margin-left:6px;font-weight:600}
.t-on{background:#238636;color:#fff}.t-late{background:#da3633;color:#fff}
.outlook-btn{display:inline-block;padding:4px 10px;margin:4px 2px;background:#0078d4;color:#fff;border-radius:4px;text-decoration:none;font-size:11px;font-weight:600}
.outlook-btn:hover{background:#106ebe}
.att-detail{display:inline-flex;align-items:center;gap:4px;padding:3px 8px;margin:2px;background:#21262d;border-radius:4px;font-size:11px;cursor:pointer}
.att-detail:hover{background:#30363d}
.att-icon{font-size:14px}
.att-viewer{margin:8px 0;border:1px solid #30363d;border-radius:4px;overflow:hidden}
.att-viewer embed,.att-viewer iframe{width:100%;height:700px;border:none}
.att-missing{padding:16px;color:#8b949e;text-align:center;font-size:12px}
.expand-btn{padding:3px 10px;border-radius:4px;cursor:pointer;background:#21262d;color:#58a6ff;border:1px solid #30363d;font-size:11px;margin:4px 0}
.expand-btn:hover{background:#30363d}
.actions{display:flex;gap:6px;margin:12px 0}
pre{tab-size:2}
</style></head><body>
<h1>LPI Intern Scoring Dashboard</h1>
<p class="sub">Full content view — L5/L6 submissions + email assignments &bull; On-time/Delayed labels &bull; May 14, 2026</p>
<div class="tabs">
<div class="tab active" onclick="switchTab('scoring')">L5/L6 Scoring</div>
<div class="tab" onclick="switchTab('emails')">Email Submissions (''' + str(len(emails_data)) + ''')</div>
<div class="tab" onclick="switchTab('export')">Export</div>
</div>
'''

# --- SCORING PANEL ---
h += '<div id="panel-scoring" class="panel active">'
h += '<div class="filter-bar">'
h += '<div class="fbtn active" onclick="filterCards(\'all\',this)">All</div>'
h += '<div class="fbtn" onclick="filterCards(\'new\',this)">New</div>'
h += '<div class="fbtn" onclick="filterCards(\'resub\',this)">Resubmissions</div>'
h += '<div class="fbtn" onclick="filterCards(\'l6only\',this)">New L6 Only</div>'
h += '<div class="fbtn" onclick="filterCards(\'scored\',this)">Scored (R1)</div>'
h += '</div>'

l5_rubric = [("q1","Q1: Diagram — 6+ labels, 8+ rels, properties",20),("q2","Q2: SQL + Cypher, non-generic insight",20),("q3","Q3: Bottleneck uses actual CSV numbers",20),("q4","Q4: Hybrid vector+graph query practical",20),("q5","Q5: Blueprint matches L6 build",20)]
l6_rubric = [("self","Self-Test: All 6 checks green",20),("overview","Project Overview (8 projects, metrics)",10),("station","Station Load (chart, overload highlighted)",10),("capacity","Capacity Tracker (deficit red/flagged)",10),("worker","Worker Coverage (matrix, SPOF flagged)",10),("nav","Navigation works",5),("deploy","Streamlit URL loads and runs",15),("nocreds","No credentials in repo",5),("readme","README has run instructions",5),("merge","seed_graph.py uses MERGE",5)]

for idx, intern in enumerate(interns_data):
    is_new = intern['isNew']
    has_flags = len(intern['flags']) > 0
    has_resub = any('resub' in f.lower() or 'redo' in f.lower() for f in intern['flags'])
    l6_only = intern['l5_pr'] is None and intern['l6_pr'] is not None

    dtype = 'new' if is_new else ('resub' if has_resub else ('l6only' if l6_only else 'scored'))
    badge_cls = 'b-red' if has_flags else ('b-yellow' if is_new else 'b-green')
    badge_txt = intern['flags'][0][:35] if has_flags else ('New' if is_new else 'Has R1 scores')

    pr_links = ''
    any_pr = intern['l5_pr'] or intern['l6_pr']
    if intern['l5_pr'] and intern['l6_pr'] and intern['l5_pr'] == intern['l6_pr']:
        pr_links = f'<a class="pr-link" href="{REPO}/{intern["l5_pr"]}/files" target="_blank">L5+L6 #{intern["l5_pr"]}</a>'
    else:
        if intern['l5_pr']:
            pr_links += f'<a class="pr-link" href="{REPO}/{intern["l5_pr"]}/files" target="_blank">L5 #{intern["l5_pr"]}</a>'
        if intern['l6_pr']:
            pr_links += f'<a class="pr-link" href="{REPO}/{intern["l6_pr"]}/files" target="_blank">L6 #{intern["l6_pr"]}</a>'

    timing_badge = ''
    if any_pr:
        ref_pr = intern['l5_pr'] or intern['l6_pr']
        if ref_pr <= DEADLINE_PR:
            timing_badge = '<span class="timing t-on">On-time</span>'
        else:
            timing_badge = '<span class="timing t-late">Delayed</span>'

    prev = ''
    if intern['prevL5'] is not None: prev += f'<span class="prev-score">R1 L5: {intern["prevL5"]}/100</span>'
    if intern['prevL6'] is not None: prev += f'<span class="prev-score">R1 L6: {intern["prevL6"]}/100</span>'

    h += f'<div class="card" data-type="{dtype}">'
    h += f'<div class="card-hdr" onclick="toggle({idx})">'
    h += f'<div><span class="card-name">{esc(intern["name"])}</span> <span style="color:#8b949e;font-size:11px">@{esc(intern["author"])}</span> {pr_links} {timing_badge} {prev}</div>'
    h += f'<span class="badge {badge_cls}">{esc(badge_txt)}</span></div>'

    h += f'<div class="card-body" id="b{idx}">'

    # Flags
    for fl in intern['flags']:
        h += f'<span class="flag">⚠ {esc(fl)}</span>'

    # L5 content + rubric
    if intern['l5_pr']:
        h += f'<div class="section-label">Level 5 — Submission Content <button class="expand-btn" onclick="expandAll(this)">Expand All</button></div>'
        pr_data = pr_content.get(str(intern['l5_pr']), {})
        l5_files = {k:v for k,v in pr_data.items() if 'level5' in k.lower() or 'level-5' in k.lower() or 'answers' in k.lower() or 'schema' in k.lower()}
        if not l5_files:
            l5_files = {k:v for k,v in pr_data.items() if k.endswith('.md')}
        h += render_file_content(intern['l5_pr'], l5_files if l5_files else pr_data)

        h += '<div class="section-label">L5 Rubric</div>'
        for rid, label, pts in l5_rubric:
            h += f'<div class="rubric-item"><input type="checkbox" id="r{idx}_l5_{rid}" onchange="calcScore({idx},\'l5\')"><span class="pts">{pts}</span><label>{esc(label)}</label></div>'
        h += f'<div class="score-total" id="st{idx}_l5">L5 Total: —/100</div>'

    # L6 content + rubric
    if intern['l6_pr']:
        h += f'<div class="section-label">Level 6 — Submission Content <button class="expand-btn" onclick="expandAll(this)">Expand All</button></div>'
        pr_num = intern['l6_pr']
        pr_data = pr_content.get(str(pr_num), {})
        l6_files = {k:v for k,v in pr_data.items() if 'level6' in k.lower() or 'level-6' in k.lower() or 'app.py' in k or 'seed_graph' in k or 'DASHBOARD' in k}
        if not l6_files:
            l6_files = {k:v for k,v in pr_data.items() if k.endswith('.py') or 'DASHBOARD' in k}
        h += render_file_content(pr_num, l6_files if l6_files else pr_data)

        h += '<div class="section-label">L6 Rubric</div>'
        for rid, label, pts in l6_rubric:
            h += f'<div class="rubric-item"><input type="checkbox" id="r{idx}_l6_{rid}" onchange="calcScore({idx},\'l6\')"><span class="pts">{pts}</span><label>{esc(label)}</label></div>'
        h += f'<div class="score-total" id="st{idx}_l6">L6 Total: —/100</div>'

    h += f'<textarea class="comment-box" id="c{idx}" placeholder="Notes..." oninput="saveC({idx})"></textarea>'
    h += f'<button class="btn btn-g" onclick="saveAll({idx})">Save</button>'
    h += '</div></div>'

h += '</div>'

# --- EMAIL PANEL ---
h += '<div id="panel-emails" class="panel">'
h += '<p style="color:#8b949e;margin-bottom:10px;font-size:13px">Daily 1-pager assignments (last 48h). Click to expand and read. Add comments below each.</p>'

for eidx, em in enumerate(emails_data):
    def _att_icon(name):
        if name.endswith('.pdf'): return '📄'
        if name.endswith('.docx'): return '📝'
        return '📎'

    att_count = len(em['attachments'])
    att_html = ''
    for aidx, att in enumerate(em['attachments']):
        aname = att['name']
        asize = att['size']
        local_file = att_file(em['name'], aname)
        is_pdf = aname.lower().endswith('.pdf')
        icon = _att_icon(aname)
        vid = f'av_{eidx}_{aidx}'

        att_html += f'<div style="margin:4px 0">'
        att_html += f'<div class="att-detail" onclick="toggleAtt(\'{vid}\')">'
        att_html += f'<span class="att-icon">{icon}</span>'
        att_html += f'<span style="color:#58a6ff">{esc(aname)}</span>'
        att_html += f'<span style="color:#484f58;font-size:10px">({asize})</span>'
        att_html += f'</div>'
        att_html += f'<div class="att-viewer" id="{vid}" style="display:none">'
        embedded, kind = embed_attachment(local_file)
        if embedded:
            att_html += embedded
        else:
            att_html += f'<div class="att-missing">File not downloaded yet — <a href="attachments/{esc(local_file)}" style="color:#58a6ff">check attachments/</a></div>'
        att_html += f'</div></div>'

    outlook_link = f'{OUTLOOK}{esc(em["email"])}'
    is_new_email = em.get('isNew', False)
    h += f'<div class="email-card">'
    h += f'<div class="email-hdr" onclick="toggleE({eidx})">'
    new_badge = '<span class="badge b-yellow" style="margin-right:4px">NEW</span>' if is_new_email else ''
    h += f'<div>{new_badge}<span class="card-name">{esc(em["name"])}</span> <span style="color:#8b949e;font-size:11px">{esc(em["email"])}</span> <span class="badge b-green">{att_count} file{"s" if att_count>1 else ""}</span></div>'
    h += f'<span style="color:#484f58;font-size:11px">{esc(em["time"])}</span></div>'
    h += f'<div class="email-body" id="e{eidx}">'
    h += f'<div style="color:#58a6ff;font-size:13px;margin-bottom:6px;font-weight:600">{esc(em["subject"])}</div>'
    h += f'<pre style="background:#0d1117;border:1px solid #21262d;border-radius:4px;padding:8px;font-size:12px;white-space:pre-wrap;margin-bottom:8px">{esc(em["body"])}</pre>'
    h += f'<div style="margin-bottom:8px">{att_html}</div>'
    h += f'<a class="outlook-btn" href="{outlook_link}" target="_blank" style="font-size:10px;padding:2px 6px;opacity:0.5">Outlook fallback</a>'
    h += f'<textarea class="comment-box" id="ec{eidx}" placeholder="Your feedback..." oninput="saveEC({eidx})"></textarea>'
    h += '</div></div>'

h += '</div>'

# --- EXPORT PANEL ---
h += '''<div id="panel-export" class="panel">
<h3 style="color:#f0f6fc;margin-bottom:8px">Export Scores</h3>
<div class="actions"><button class="btn btn-g" onclick="genExport()">Generate JSON</button>
<button class="btn btn-b" onclick="navigator.clipboard.writeText(document.getElementById('ej').textContent).then(()=>alert('Copied!'))">Copy</button></div>
<pre id="ej" style="background:#161b22;border:1px solid #30363d;border-radius:8px;padding:12px;margin-top:8px;font-size:11px;max-height:500px;overflow:auto"></pre>
</div>'''

# --- JAVASCRIPT ---
h += '''<script>
const L5R=[["q1",20],["q2",20],["q3",20],["q4",20],["q5",20]];
const L6R=[["self",20],["overview",10],["station",10],["capacity",10],["worker",10],["nav",5],["deploy",15],["nocreds",5],["readme",5],["merge",5]];
const INTERNS=''' + json.dumps([{"key":i["key"],"l5_pr":i["l5_pr"],"l6_pr":i["l6_pr"]} for i in interns_data]) + ''';

function switchTab(n){document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));
document.querySelectorAll('.panel').forEach(p=>p.classList.remove('active'));
event.target.classList.add('active');document.getElementById('panel-'+n).classList.add('active')}

function toggle(i){document.getElementById('b'+i).classList.toggle('open');loadSaved(i)}
function toggleE(i){document.getElementById('e'+i).classList.toggle('open');
var s=JSON.parse(localStorage.getItem('lpi-ec')||'{}');
var el=document.getElementById('ec'+i);if(s[i])el.value=s[i]}

function filterCards(f,el){document.querySelectorAll('.fbtn').forEach(b=>b.classList.remove('active'));
el.classList.add('active');document.querySelectorAll('.card').forEach(c=>{
c.style.display=f==='all'?'':c.dataset.type===f?'':'none'})}

function calcScore(idx,type){
var rubric=type==='l5'?L5R:L6R;var total=0;var saved=JSON.parse(localStorage.getItem('lpi-s-'+INTERNS[idx].key)||'{}');
rubric.forEach(function(r){var el=document.getElementById('r'+idx+'_'+type+'_'+r[0]);
if(el&&el.checked){total+=r[1];saved[type+'_'+r[0]]=true}else{delete saved[type+'_'+r[0]]}});
saved[type+'Score']=total;localStorage.setItem('lpi-s-'+INTERNS[idx].key,JSON.stringify(saved));
document.getElementById('st'+idx+'_'+type).textContent=(type==='l5'?'L5':'L6')+' Total: '+total+'/100'}

function saveC(idx){var saved=JSON.parse(localStorage.getItem('lpi-s-'+INTERNS[idx].key)||'{}');
saved.comment=document.getElementById('c'+idx).value;
localStorage.setItem('lpi-s-'+INTERNS[idx].key,JSON.stringify(saved))}

function saveEC(idx){var s=JSON.parse(localStorage.getItem('lpi-ec')||'{}');
s[idx]=document.getElementById('ec'+idx).value;localStorage.setItem('lpi-ec',JSON.stringify(s))}

function loadSaved(idx){var saved=JSON.parse(localStorage.getItem('lpi-s-'+INTERNS[idx].key)||'{}');
if(saved.comment)document.getElementById('c'+idx).value=saved.comment;
['l5','l6'].forEach(function(type){var rubric=type==='l5'?L5R:L6R;
rubric.forEach(function(r){var el=document.getElementById('r'+idx+'_'+type+'_'+r[0]);
if(el&&saved[type+'_'+r[0]])el.checked=true});
if(saved[type+'Score']!==undefined){var st=document.getElementById('st'+idx+'_'+type);
if(st)st.textContent=(type==='l5'?'L5':'L6')+' Total: '+saved[type+'Score']+'/100'}})}

function saveAll(idx){var btn=event.target;btn.textContent='Saved!';btn.style.background='#1f6feb';
setTimeout(function(){btn.textContent='Save';btn.style.background=''},1200)}

function expandAll(btn){var section=btn.parentElement.nextElementSibling;
while(section&&section.tagName==='DETAILS'){section.open=!section.open;section=section.nextElementSibling}
if(!section||section.tagName!=='DETAILS'){
var parent=btn.closest('.card-body');if(parent){var details=parent.querySelectorAll('details');
var anyOpen=Array.from(details).some(d=>d.open);details.forEach(d=>d.open=!anyOpen)}}}

function toggleAtt(id){var el=document.getElementById(id);if(el)el.style.display=el.style.display==='none'?'block':'none'}

function genExport(){var out={};INTERNS.forEach(function(intern){
var saved=JSON.parse(localStorage.getItem('lpi-s-'+intern.key)||'{}');
if(saved.l5Score!==undefined||saved.l6Score!==undefined){
out[intern.key]={l5_score:saved.l5Score||null,l6_score:saved.l6Score||null,
comment:saved.comment||'',scored_at:new Date().toISOString()}}});
document.getElementById('ej').textContent=JSON.stringify(out,null,2)}
</script></body></html>'''

with open('scoring-dashboard.html', 'w', encoding='utf-8') as f:
    f.write(h)

print(f'Dashboard built: {len(h)//1024}KB with {len(interns_data)} interns, {len(emails_data)} emails, {len(pr_content)} PR diffs embedded')
