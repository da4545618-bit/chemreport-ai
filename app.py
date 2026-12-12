import os, re, json, requests, pandas as pd, streamlit as st, plotly.express as px
import mimetypes
mimetypes.add_type("text/javascript", ".js", True)
from datetime import datetime
from urllib.parse import quote
from io import BytesIO

st.set_page_config(page_title="CHEMREPORT AI | Intelligence Suite", page_icon="⚗️", layout="wide", initial_sidebar_state="expanded")

st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap');
:root{--bg:#07111f;--panel:#0d1c2e;--panel2:#10263c;--line:#1c3d58;--cyan:#55e6ff;--blue:#4b8dff;--violet:#a78bfa;--text:#eaf4ff;--muted:#8ca7bf}
.stApp{background:radial-gradient(ellipse at 78% 0%,rgba(28,103,158,.22),transparent 35%),linear-gradient(135deg,#050d18 0%,#081727 55%,#0a1c30 100%);color:var(--text);font-family:Inter,sans-serif}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#071321,#0b1d30);border-right:1px solid #1a3851}
[data-testid="stSidebar"] *{color:#dceeff}
.block-container{max-width:1500px;padding-top:2rem;padding-bottom:3rem}
h1,h2,h3{letter-spacing:-.035em;color:#f1f8ff}
h1{font-weight:800}
p,li,label{color:#c3d5e6}
[data-testid="stMetric"]{background:linear-gradient(145deg,rgba(16,43,67,.95),rgba(10,27,44,.95));border:1px solid #1c4968;padding:16px;border-radius:15px;box-shadow:0 8px 30px rgba(0,0,0,.18)}
[data-testid="stMetricValue"]{color:#70eaff}
.stButton>button,.stDownloadButton>button{border:1px solid #2b789e;background:linear-gradient(100deg,#123e5d,#145a77);color:white;border-radius:10px;font-weight:700;transition:all .25s;box-shadow:0 0 0 rgba(85,230,255,0)}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:#70eaff;box-shadow:0 0 22px rgba(85,230,255,.28);transform:translateY(-1px)}
div[data-baseweb="input"]>div,div[data-baseweb="textarea"]>div,div[data-baseweb="select"]>div{background:#0c2034!important;border-color:#234965!important}
[data-testid="stTabs"] button{color:#b8d0e4;font-weight:700}
[data-testid="stTabs"] button[aria-selected="true"]{color:#66e7ff;border-bottom:2px solid #66e7ff}
hr{border-color:#1b3a53}
.hero{position:relative;overflow:hidden;padding:30px 32px;border:1px solid #23516c;border-radius:22px;background:linear-gradient(115deg,rgba(15,44,69,.97),rgba(9,24,41,.92));box-shadow:0 15px 55px rgba(0,0,0,.28)}
.hero:after{content:"";position:absolute;width:380px;height:380px;right:-100px;top:-210px;border-radius:50%;border:1px solid rgba(85,230,255,.25);box-shadow:0 0 0 25px rgba(85,230,255,.025),0 0 0 55px rgba(85,230,255,.02),0 0 70px rgba(85,230,255,.15);animation:pulse 4s ease-in-out infinite}
@keyframes pulse{0%,100%{transform:scale(.96);opacity:.55}50%{transform:scale(1.06);opacity:1}}
.eyebrow{font-family:'Space Mono';font-size:11px;letter-spacing:.18em;color:#62e6ff;text-transform:uppercase}
.hero-title{font-size:clamp(28px,3vw,46px);font-weight:800;margin:8px 0 6px;color:#f2f9ff}
.hero-sub{font-size:15px;color:#a9c4d9;max-width:720px}
.glow-card{padding:18px;border-radius:16px;background:linear-gradient(145deg,rgba(16,43,66,.92),rgba(8,25,42,.92));border:1px solid #1b4662;min-height:130px;box-shadow:inset 0 1px rgba(255,255,255,.03);transition:.25s}
.glow-card:hover{border-color:#55e6ff;box-shadow:0 0 25px rgba(65,203,255,.12);transform:translateY(-2px)}
.card-label{font-family:'Space Mono';font-size:10px;letter-spacing:.13em;color:#80a9c7}
.card-value{font-size:25px;font-weight:800;color:#eaf8ff;margin-top:10px}
.card-note{font-size:12px;color:#8faec6;margin-top:5px}
.pill{display:inline-block;border:1px solid #28617e;border-radius:999px;padding:5px 10px;color:#74e8ff;font-size:11px;font-family:'Space Mono';background:rgba(34,117,150,.12)}
.section-kicker{font-family:'Space Mono';font-size:11px;color:#5edff8;letter-spacing:.16em;margin-bottom:5px}
.flow-wrap{padding:20px;border:1px solid #204b68;border-radius:17px;background:linear-gradient(135deg,#0b1e31,#0a1727)}
.flow{display:flex;align-items:center;justify-content:space-between;gap:9px;flex-wrap:wrap}
.node{flex:1;min-width:120px;text-align:center;padding:16px 10px;border:1px solid #28617e;border-radius:13px;background:linear-gradient(160deg,#12324b,#0b2033);color:#dff8ff;box-shadow:0 0 15px rgba(70,207,255,.08);animation:nodeglow 3s ease-in-out infinite}
.node:nth-child(3){animation-delay:.4s}.node:nth-child(5){animation-delay:.8s}.node:nth-child(7){animation-delay:1.2s}
.node strong{display:block;font-size:13px}.node small{color:#8fb4ce;font-size:10px}
.arrow{color:#5ce6ff;font-size:22px;text-shadow:0 0 12px #45cfff}
@keyframes nodeglow{0%,100%{box-shadow:0 0 8px rgba(70,207,255,.08);border-color:#28617e}50%{box-shadow:0 0 22px rgba(70,207,255,.24);border-color:#56dfff}}
.status-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#55f0bb;box-shadow:0 0 12px #55f0bb;margin-right:7px;animation:blink 1.5s infinite}
@keyframes blink{50%{opacity:.3}}
.small-muted{color:#8da9bf;font-size:12px}
</style>
""",unsafe_allow_html=True)

# data access
@st.cache_data(ttl=3600,show_spinner=False)
def pubchem_search(term):
    u=f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{quote(term)}/cids/JSON"
    r=requests.get(u,timeout=20); r.raise_for_status()
    return r.json().get("IdentifierList",{}).get("CID",[])
@st.cache_data(ttl=3600,show_spinner=False)
def pubchem_props(cid):
    fields="MolecularFormula,MolecularWeight,IUPACName,CanonicalSMILES,IsomericSMILES,InChIKey,XLogP,TPSA,HBondDonorCount,HBondAcceptorCount,Complexity,Charge"
    u=f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/{fields}/JSON"
    r=requests.get(u,timeout=20);r.raise_for_status()
    return r.json()["PropertyTable"]["Properties"][0]
@st.cache_data(ttl=3600,show_spinner=False)
def pubchem_synonyms(cid):
    r=requests.get(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/synonyms/JSON",timeout=20);r.raise_for_status()
    return r.json().get("InformationList",{}).get("Information",[{}])[0].get("Synonym",[])[:10]
def counts(formula):
    return {e:int(n or 1) for e,n in re.findall(r'([A-Z][a-z]?)(\d*)',formula or '')}
def gemini(prompt):
    key=os.getenv("GEMINI_API_KEY","")
    if not key:return "Gemini غير مفعّل. أضيفي GEMINI_API_KEY في Streamlit Secrets لتشغيل المساعد."
    try:
        from google import genai
        c=genai.Client(api_key=key)
        return c.models.generate_content(model="gemini-3.5-flash-lite",contents=prompt).text
    except Exception as e:return f"Gemini connection error: {e}"
def sdf_html(cid):
    r=requests.get(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/record/SDF?record_type=3d",timeout=25)
    if not r.ok or not r.text.strip():return None
    sdf=json.dumps(r.text)
    return f"""<div id="mol3d" style="height:520px;width:100%;background:#071321;border:1px solid #1d4967;border-radius:16px"></div>
    <script src="https://3Dmol.org/build/3Dmol-min.js"></script><script>
    let el=document.getElementById('mol3d');let v=$3Dmol.createViewer(el,{{backgroundColor:'#071321'}});
    v.addModel({sdf},'sdf');v.setStyle({{}},{{stick:{{radius:.18,color:'#8bdcff'}},sphere:{{scale:.24}}}});
    v.setStyle({{elem:'N'}},{{stick:{{radius:.23,color:'#55a7ff'}},sphere:{{scale:.34,color:'#55a7ff'}}}});
    v.setStyle({{elem:'S'}},{{stick:{{radius:.23,color:'#f6c85f'}},sphere:{{scale:.36,color:'#f6c85f'}}}});
    v.zoomTo();v.render();</script>"""
def make_pdf(data):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.lib.units import mm
        buf=BytesIO();doc=SimpleDocTemplate(buf,pagesize=A4,rightMargin=18*mm,leftMargin=18*mm)
        styles=getSampleStyleSheet(); story=[Paragraph("CHEMREPORT AI — Compound Dossier",styles["Title"]),Spacer(1,8)]
        story.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}",styles["Normal"]))
        story.append(Paragraph(f"PubChem CID: {data['cid']}",styles["Normal"]));story.append(Spacer(1,12))
        rows=[["Property","Retrieved value"]]+[[str(k),str(v)] for k,v in data["props"].items() if v is not None]
        t=Table(rows,colWidths=[55*mm,110*mm]);t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#12324b")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.grey),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#edf5fa")])]))
        story.extend([t,Spacer(1,12),Paragraph("Evidence note: values shown are retrieved from PubChem and are not laboratory measurements.",styles["Italic"])])
        doc.build(story);return buf.getvalue()
    except Exception as e:return None

if "current" not in st.session_state:st.session_state.current=None
if "history" not in st.session_state:st.session_state.history=[]
if "compare" not in st.session_state:st.session_state.compare=[]
if "notes" not in st.session_state:st.session_state.notes=[]
if "tutor_answer" not in st.session_state:st.session_state.tutor_answer=""

with st.sidebar:
    st.markdown("<div class='eyebrow'>CHEMREPORT / CONTROL</div>",unsafe_allow_html=True)
    st.markdown("## ⚗️ CHEMREPORT AI")
    st.caption("INTELLIGENCE LAB SUITE  •  v3.0")
    page=st.radio("WORKSPACE",["Overview Dashboard","Compound Analyzer","Molecular 3D Lab","AI Intelligence Center","Compound Comparison","Virtual Lab Notebook","Safety & Evidence","Reports & Export"],label_visibility="visible")
    st.divider()
    st.markdown("<span class='status-dot'></span> SYSTEM READY",unsafe_allow_html=True)
    st.caption(f"Session compounds: {len(st.session_state.history)}")
    st.caption("Data layer: PubChem PUG REST")

st.markdown("<div class='hero'><div class='eyebrow'>FACULTY OF SCIENCE • APPLIED IT PROJECT</div><div class='hero-title'>CHEMREPORT <span style='color:#63e6ff'>AI</span></div><div class='hero-sub'>An intelligent chemistry workspace for compound identification, molecular visualization, evidence-aware analysis and scientific reporting.</div><br><span class='pill'>AI-ASSISTED CHEMISTRY</span> &nbsp; <span class='pill'>LIVE DATA PIPELINE</span> &nbsp; <span class='pill'>3D MOLECULAR LAB</span></div>",unsafe_allow_html=True)
st.write("")
st.warning("Educational decision-support prototype. It does not replace wet-lab tests, official safety documentation, or expert review.")

if page=="Overview Dashboard":
    st.markdown("<div class='section-kicker'>01 / COMMAND CENTER</div>",unsafe_allow_html=True)
    st.header("Research Overview")
    a,b,c,d=st.columns(4)
    a.metric("Compounds analyzed",len(st.session_state.history))
    b.metric("Comparison queue",len(st.session_state.compare))
    c.metric("Lab notes",len(st.session_state.notes))
    d.metric("Data source","PUBCHEM")
    st.write("")
    st.markdown("### System architecture")
    st.markdown("""<div class='flow-wrap'><div class='flow'>
    <div class='node'>⌕<strong>USER INPUT</strong><small>Name / CID</small></div><div class='arrow'>➜</div>
    <div class='node'>◈<strong>ENTITY RESOLUTION</strong><small>PubChem lookup</small></div><div class='arrow'>➜</div>
    <div class='node'>⚛<strong>CHEM ENGINE</strong><small>Formula / descriptors</small></div><div class='arrow'>➜</div>
    <div class='node'>✧<strong>AI REASONING</strong><small>Explain with caveats</small></div><div class='arrow'>➜</div>
    <div class='node'>▤<strong>DELIVERABLES</strong><small>Charts / reports</small></div></div></div>""",unsafe_allow_html=True)
    st.write("")
    st.markdown("### Workspace modules")
    modules=[("01","Compound Analyzer","Resolve compound identity and retrieve molecular descriptors."),("02","Molecular 3D Lab","Inspect available 3D conformers and highlight N / S atoms."),("03","AI Intelligence","Ask evidence-aware chemistry questions using Gemini."),("04","Comparison Lab","Compare molecular descriptors across compounds."),("05","Virtual Notebook","Record real observations and experimental notes."),("06","Evidence & Safety","Track provenance, uncertainty and safety-source gaps."),("07","Report Studio","Export compound dossiers for review.")]
    for row in range(0,len(modules),3):
        cols=st.columns(3)
        for col,item in zip(cols,modules[row:row+3]):
            col.markdown(f"<div class='glow-card'><div class='card-label'>MODULE {item[0]}</div><div class='card-value' style='font-size:18px'>{item[1]}</div><div class='card-note'>{item[2]}</div></div>",unsafe_allow_html=True)
    st.write("")
    st.markdown("### Analysis pipeline")
    st.progress(0.82,text="Prototype modules configured • live analysis begins when a compound is submitted")
    st.caption("The progress indicator is a visual status element, not a measured model-accuracy score.")

elif page=="Compound Analyzer":
    st.markdown("<div class='section-kicker'>02 / MOLECULAR INTELLIGENCE</div>",unsafe_allow_html=True)
    st.header("Smart Compound Analyzer")
    q=st.text_input("COMPOUND QUERY",placeholder="Try caffeine, thiourea, aspirin or a PubChem CID")
    if st.button("▶ RUN COMPOUND ANALYSIS",type="primary",use_container_width=True) and q.strip():
        try:
            ids=[int(q)] if q.strip().isdigit() else pubchem_search(q.strip())
            if not ids:st.error("No match found in PubChem. Try another recognized name or CID.")
            else:
                p=pubchem_props(ids[0]);syn=pubchem_synonyms(ids[0])
                st.session_state.current={"cid":ids[0],"props":p,"synonyms":syn,"query":q}
                st.session_state.history.insert(0,{"query":q,"cid":ids[0],"time":datetime.now().isoformat(timespec="minutes")})
                st.success("Compound resolved. Retrieved fields are ready for review.")
        except Exception as e:st.error(f"PubChem lookup failed: {e}")
    cur=st.session_state.current
    if cur:
        p=cur["props"];formula=p.get("MolecularFormula","");el=counts(formula)
        st.markdown(f"### {p.get('IUPACName') or cur['query']}  <span class='pill'>CID {cur['cid']}</span>",unsafe_allow_html=True)
        m1,m2,m3,m4=st.columns(4)
        m1.metric("MOLECULAR FORMULA",formula or "N/A");m2.metric("MOLECULAR WEIGHT",p.get("MolecularWeight","N/A"));m3.metric("XLOGP",p.get("XLogP","N/A"));m4.metric("TPSA",p.get("TPSA","N/A"))
        left,right=st.columns([1.2,1])
        with left:
            st.markdown("#### Elemental fingerprint")
            df=pd.DataFrame({"Element":["C","H","N","O","S","Cl","Br","F"],"Atom count":[el.get(x,0) for x in ["C","H","N","O","S","Cl","Br","F"]]})
            fig=px.bar(df,x="Element",y="Atom count",text="Atom count",color="Element",template="plotly_dark")
            fig.update_layout(height=320,showlegend=False,paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dceeff")
            st.plotly_chart(fig,use_container_width=True)
        with right:
            st.markdown("#### Molecular descriptors")
            st.dataframe(pd.DataFrame([{"Descriptor":k,"Value":v} for k,v in p.items() if k not in ["CID","IUPACName"]]),hide_index=True,use_container_width=True,height=320)
        st.info("Element counts are parsed from the retrieved molecular formula. They indicate formula composition; they do NOT confirm experimental N/S detection.")
        st.markdown("#### Identity & source verification")
        st.write("Synonyms:",", ".join(cur["synonyms"]) or "No synonyms returned.")
        st.link_button("Open PubChem compound record",f"https://pubchem.ncbi.nlm.nih.gov/compound/{cur['cid']}")
        x,y=st.columns(2)
        with x:
            if st.button("＋ ADD TO COMPARISON",use_container_width=True):
                if cur["cid"] not in [z["cid"] for z in st.session_state.compare]:st.session_state.compare.append({"cid":cur["cid"],"props":p})
                st.success("Added to comparison queue.")
        with y:
            if st.button("✧ EXPLAIN WITH AI",use_container_width=True):
                st.session_state.explain=gemini("Explain for undergraduate chemistry. Use only supplied data for specific values, do not invent measured properties or hazards, distinguish facts from general interpretation. Data: "+json.dumps(p))
        if st.session_state.get("explain"):st.markdown("#### AI interpretation");st.write(st.session_state.explain)
    else:st.markdown("<div class='flow-wrap'>Enter a compound above to activate the analysis pipeline and populate the live dashboard.</div>",unsafe_allow_html=True)

elif page=="Molecular 3D Lab":
    st.markdown("<div class='section-kicker'>03 / STRUCTURAL VISUALIZATION</div>",unsafe_allow_html=True)
    st.header("Interactive Molecular 3D Lab")
    st.write("Load a PubChem CID to inspect an available three-dimensional conformer.")
    default=str(st.session_state.current["cid"]) if st.session_state.current else ""
    cid=st.text_input("PUBCHEM CID",value=default,placeholder="Example: 2519")
    if st.button("◉ GENERATE 3D VIEW",type="primary") and cid.isdigit():
        with st.spinner("Retrieving 3D conformer..."):
            try:
                h=sdf_html(int(cid))
                if h:st.components.v1.html(h,height=540,scrolling=False)
                else:st.warning("A 3D conformer is not available from PubChem for this CID.")
            except Exception as e:st.error(str(e))
    st.caption("Blue highlights indicate nitrogen and gold highlights indicate sulfur in the viewer. Availability depends on PubChem's 3D record.")

elif page=="AI Intelligence Center":
    st.markdown("<div class='section-kicker'>04 / REASONING & LEARNING</div>",unsafe_allow_html=True)
    st.header("AI Chemistry Intelligence Center")
    st.markdown("<div class='flow-wrap'><div class='flow'><div class='node'>01<strong>INPUT</strong><small>Question</small></div><div class='arrow'>➜</div><div class='node'>02<strong>CONTEXT</strong><small>Compound data</small></div><div class='arrow'>➜</div><div class='node'>03<strong>GEMINI</strong><small>Explanation</small></div><div class='arrow'>➜</div><div class='node'>04<strong>REVIEW</strong><small>Human validation</small></div></div></div>",unsafe_allow_html=True)
    q=st.text_area("Ask your chemistry question",placeholder="Explain how the functional groups influence polarity...")
    if st.button("✧ ASK CHEMREPORT AI",type="primary"):
        context=st.session_state.current["props"] if st.session_state.current else {}
        st.session_state.tutor_answer=gemini("You are an educational chemistry tutor. Answer clearly and accurately. Never invent experimental values, references or safety classifications. State uncertainty and distinguish retrieved facts from interpretation. Context: "+json.dumps(context)+"\nQuestion: "+q)
    if st.session_state.tutor_answer:st.markdown("### AI response");st.write(st.session_state.tutor_answer)
    st.caption("Requires a Gemini API key. AI explanations are educational and must be checked against authoritative chemistry sources.")

elif page=="Compound Comparison":
    st.markdown("<div class='section-kicker'>05 / COMPARATIVE ANALYTICS</div>",unsafe_allow_html=True)
    st.header("Compound Comparison Lab")
    st.write("Add compounds from Compound Analyzer. Compare the descriptors returned by PubChem.")
    if st.session_state.compare:
        rows=[]
        for z in st.session_state.compare:
            p=z["props"];rows.append({"CID":z["cid"],"Formula":p.get("MolecularFormula"),"Molecular weight":p.get("MolecularWeight"),"XLogP":p.get("XLogP"),"TPSA":p.get("TPSA"),"H-bond donors":p.get("HBondDonorCount"),"H-bond acceptors":p.get("HBondAcceptorCount")})
        df=pd.DataFrame(rows);st.dataframe(df,use_container_width=True,hide_index=True)
        if len(df)>1:
            f=px.bar(df,x="CID",y="Molecular weight",color="CID",template="plotly_dark",title="Molecular weight comparison")
            f.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",font_color="#dceeff")
            st.plotly_chart(f,use_container_width=True)
        if st.button("CLEAR COMPARISON QUEUE"):st.session_state.compare=[]
    else:st.info("Your comparison queue is empty. Analyze a compound and choose Add to Comparison.")

elif page=="Virtual Lab Notebook":
    st.markdown("<div class='section-kicker'>06 / EXPERIMENTAL RECORDS</div>",unsafe_allow_html=True)
    st.header("Virtual Laboratory Notebook")
    st.caption("Record observations you actually made. The app does not fabricate or validate experimental outcomes.")
    t=st.text_input("Experiment title / compound")
    date=st.date_input("Experiment date",value=datetime.now().date())
    obs=st.text_area("Experimental observations",height=130)
    interp=st.text_area("Interpretation / notes",height=100)
    if st.button("SAVE LAB ENTRY",type="primary"):
        if t.strip() and obs.strip():
            st.session_state.notes.append({"title":t,"date":str(date),"observation":obs,"interpretation":interp})
            st.success("Entry saved for this session.")
        else:st.warning("Enter a title and observations first.")
    for n in reversed(st.session_state.notes):
        with st.expander(f"{n['date']} • {n['title']}"):
            st.write("Observation:",n["observation"]);st.write("Interpretation:",n["interpretation"])
    if st.session_state.notes:st.download_button("EXPORT NOTEBOOK JSON",json.dumps(st.session_state.notes,ensure_ascii=False,indent=2),"lab_notebook.json","application/json")

elif page=="Safety & Evidence":
    st.markdown("<div class='section-kicker'>07 / TRUST & TRACEABILITY</div>",unsafe_allow_html=True)
    st.header("Safety & Evidence Center")
    st.markdown("<div class='flow-wrap'><div class='flow'><div class='node'>SOURCE<strong>PubChem</strong><small>Retrieved record</small></div><div class='arrow'>➜</div><div class='node'>CLASSIFY<strong>Evidence type</strong><small>Database / predicted</small></div><div class='arrow'>➜</div><div class='node'>REVIEW<strong>Human check</strong><small>Verify before use</small></div></div></div>",unsafe_allow_html=True)
    st.subheader("Evidence labels")
    st.markdown("- **Database-retrieved:** a value returned by the named database.\n- **Calculated from formula:** e.g. atom counts parsed from a molecular formula.\n- **AI interpretation:** explanatory text generated by a model; not experimental evidence.\n- **Not available:** a missing value must remain missing rather than being guessed.")
    st.subheader("Safety information")
    st.warning("This prototype does not yet integrate an authoritative GHS/SDS database. Do not use AI-generated text as a substitute for an official Safety Data Sheet.")
    if st.session_state.current:
        st.write("Current record:",st.session_state.current["props"].get("IUPACName",""),"• PubChem CID",st.session_state.current["cid"])
        st.link_button("Open PubChem record",f"https://pubchem.ncbi.nlm.nih.gov/compound/{st.session_state.current['cid']}")
    st.markdown("#### Recommended review checklist")
    st.checkbox("Confirm compound identity and synonym")
    st.checkbox("Check each property against its source")
    st.checkbox("Consult the official SDS before laboratory handling")
    st.checkbox("Label all predicted or AI-generated statements")

elif page=="Reports & Export":
    st.markdown("<div class='section-kicker'>08 / SCIENTIFIC DELIVERABLES</div>",unsafe_allow_html=True)
    st.header("Report Studio")
    cur=st.session_state.current
    if cur:
        p=cur["props"]
        payload={"generated_at":datetime.now().isoformat(timespec="minutes"),"source":"PubChem PUG REST","cid":cur["cid"],"query":cur["query"],"properties":p,"evidence_note":"Retrieved database fields; not laboratory measurements."}
        st.markdown("#### Report preview")
        st.json(payload)
        st.download_button("DOWNLOAD STRUCTURED JSON",json.dumps(payload,ensure_ascii=False,indent=2),"chemreport_dossier.json","application/json")
        pdf=make_pdf(cur)
        if pdf:st.download_button("DOWNLOAD PDF DOSSIER",pdf,"chemreport_dossier.pdf","application/pdf")
        else:st.info("PDF generation unavailable. Install reportlab from requirements and retry.")
    else:st.info("Analyze a compound first to populate the report studio.")

st.divider()
st.markdown("<div style='display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;color:#7898b2;font-size:11px;font-family:Space Mono'><span>CHEMREPORT AI • APPLIED IT PROJECT</span><span>DATA TRACEABILITY • HUMAN REVIEW • SCIENTIFIC INTEGRITY</span></div>",unsafe_allow_html=True)
