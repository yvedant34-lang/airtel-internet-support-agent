import json,os,sys
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor as C
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR as CN
from pptx.enum.text import PP_ALIGN as A, MSO_ANCHOR as M
from pptx.oxml.ns import qn
from lxml import etree
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import business_case as bc
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cfg=json.load(open(f'{R}/deck/deck_config.json'))
rp=f'{R}/evals/results.json'; RES=json.load(open(rp)) if os.path.exists(rp) else {}
RED,INK,GR,LT,W,GN=[C.from_string(x) for x in('D90000','1A1A1A','5F5F5F','F4F2F0','FFFFFF','1B7F3B')]
P=Presentation(); P.slide_width=I(13.333); P.slide_height=I(7.5); F='Inter'
def text(s,x,y,w,h,t,z=16,b=False,c=INK,al=A.LEFT,an=M.TOP,ls=1.08):
    tb=s.shapes.add_textbox(I(x),I(y),I(w),I(h)); fill(tb.text_frame,t,z,b,c,al,an,ls); return tb
def fill(tf,t,z,b=False,c=INK,al=A.LEFT,an=M.TOP,ls=1.08):
    tf.word_wrap=True; tf.vertical_anchor=an; tf.margin_left=tf.margin_right=I(.02); tf.margin_top=tf.margin_bottom=I(.02)
    for i,p in enumerate(t if isinstance(t,list) else [t]):
        q=tf.paragraphs[0] if i==0 else tf.add_paragraph(); q.alignment=al; q.line_spacing=ls
        if i: q.space_before=Pt(z*.35)
        for r in (p if isinstance(p,list) else [p]):
            tx,o=(r if isinstance(r,tuple) else (r,{})); n=q.add_run(); n.text=tx
            n.font.name=F; n.font.size=Pt(o.get('z',z)); n.font.bold=o.get('b',b); n.font.color.rgb=o.get('c',c)
            if 'u' in o: n.hyperlink.address=o['u']
def box(s,x,y,w,h,t,z=13,bg=LT,c=INK,b=False,line=None,al=A.CENTER):
    q=s.shapes.add_shape(S.RECTANGLE,I(x),I(y),I(w),I(h)); q.shadow.inherit=False
    q.fill.solid(); q.fill.fore_color.rgb=bg
    if line: q.line.color.rgb=line; q.line.width=Pt(1.25)
    else: q.line.fill.background()
    fill(q.text_frame,t,z,b,c,al,M.MIDDLE,1.0); q.text_frame.margin_left=q.text_frame.margin_right=I(.08); return q
def arrow(s,a,i,b,j,c=GR,elbow=False):
    k=s.shapes.add_connector(CN.ELBOW if elbow else CN.STRAIGHT,0,0,0,0); k.begin_connect(a,i); k.end_connect(b,j)
    k.line.color.rgb=c; k.line.width=Pt(1.5); ln=k.line._get_or_add_ln(); e=etree.SubElement(ln,qn('a:tailEnd')); e.set('type','triangle')
def slide(n,title,notes):
    s=P.slides.add_slide(P.slide_layouts[5])
    t=s.shapes.title; t.left,t.top,t.width,t.height=I(.6),I(.45),I(12.1),I(1.15); fill(t.text_frame,title,28,True,INK,A.LEFT,M.TOP,1.0)
    text(s,12.2,6.98,.6,.3,str(n),11,c=GR,al=A.RIGHT); s.notes_slide.notes_text_frame.text=notes; return s
def table(s,x,y,ws,rows,rh,z=13,head=True,colors=None):
    g=s.shapes.add_table(len(rows),len(ws),I(x),I(y),I(sum(ws)),I(rh*len(rows))); T=g.table
    st=g._element.graphic.graphicData.tbl.tblPr; st.set('bandRow','0'); st.set('firstRow','0')
    for i,w in enumerate(ws): T.columns[i].width=I(w)
    for r,row in enumerate(rows):
        T.rows[r].height=I(rh)
        for k,v in enumerate(row):
            ce=T.cell(r,k); ce.fill.solid(); hd=head and r==0; ce.fill.fore_color.rgb=INK if hd else (LT if r%2==0 else W)
            col=W if hd else INK
            if v in('PASS',): col=GN
            if v in('FAIL',): col=RED
            fill(ce.text_frame,v,z,hd or k==0 or v in('PASS','FAIL'),col,A.LEFT,M.MIDDLE,1.0)
            ce.margin_left=I(.12); ce.margin_right=I(.08); ce.margin_top=ce.margin_bottom=I(.03); ce.vertical_anchor=M.MIDDLE
    return T
cr=lambda v:f'₹{v/1e7:.2f} crore' if v>=1e7 else f'₹{v/1e5:.0f} lakh'
lk=lambda v:f'{v/1e5:.1f} lakh'
b,lo,hi=bc.run('Base'),bc.run('Low'),bc.run('High')
# 1 Title
s=P.slides.add_slide(P.slide_layouts[5]); t=s.shapes.title; t.left,t.top,t.width,t.height=I(.8),I(1.9),I(11.2),I(1.9)
fill(t.text_frame,'A voice agent that answers “my internet is not working”',44,True,INK,A.LEFT,M.TOP,1.0)
box(s,.8,1.45,1.1,.09,'',bg=RED)
text(s,.8,4.0,11,.9,['Airtel · Internet support · Inbound calls','For the head of customer support'],20,c=GR)
text(s,.8,5.35,11,.4,cfg['presenter'],18,True)
text(s,.8,6.85,11.8,.35,'Mesa School case study. Mock API and mock data. Not affiliated with or endorsed by Airtel.',11,c=GR)
s.notes_slide.notes_text_frame.text='I will show three things: the agent works, it is safe, and it pays. Everything the agent says about a customer comes from a mock API with test records.'
# 2 Problem
s=slide(2,f'“No internet” calls cost about {cr(b["today"])} a month (estimate), and many have a simple cause',
 f'Volume build: 15.4 million Homes customers x 5% who call in a month = {b["calls"]:,.0f} calls. x 35% about no internet = {b["scope"]:,.0f}. x Rs {b["human"]:.0f} per call = Rs {b["today"]:,.0f}. Only the 15.4 million is an Airtel figure. The 5% and 35% are my estimates: the first thing the pilot does is replace them with your call-centre data. Homes only, so mobile-data calls would add to this. Cost per call: $6 per agent hour is the low end of the published $6 to $14 range; 4 calls an hour is the same source\'s worked example; Rs 92 per dollar is an estimate.')
text(s,.6,1.95,4.3,.35,'Who calls',14,True,RED); text(s,.6,2.28,4.3,1.0,'A customer at home, working or studying, whose internet has stopped. They want a fix now.',16)
text(s,.6,3.55,4.3,.35,'Why they call',14,True,RED); text(s,.6,3.88,4.3,1.0,'Often an area outage, data used up, or a loose cable.',16)
text(s,.6,4.95,4.3,.35,'What it takes today',14,True,RED); text(s,.6,5.28,4.3,1.0,'A person verifies, checks and logs every call.',16)
table(s,5.3,1.95,[2.35,1.75,3.35],[['Per month','Number','Where it comes from'],
 ['Homes customers','1.54 crore','Source: Airtel Q2 FY27 media release, 5 Nov 2026'],
 ['Support calls',lk(b['calls']),'Estimate: 5% of Homes customers call each month'],
 ['“No internet” calls',lk(b['scope']),'Estimate: 35% of support calls'],
 ['Cost of one human call',f'₹{b["human"]:.0f}','Estimate: $6 an hour (SSGSERV, 2026) ÷ 4 calls an hour × ₹92'],
 ['Cost today',cr(b['today']),'Estimate: calls × cost per call']],.7,13)
text(s,.6,6.75,11,.35,'Who calls and why: Mesa Airtel case pack, page 2. SSGSERV: ssgserv.com, Call Center Outsourcing Cost in India.',11,c=GR)
# 3 Why
s=slide(3,'The agent can do the whole first check, so people handle only the calls that need them',
 'Left column is the work a person does today on every call. Middle is what the agent does in its place, with the tool that does it. Why now: the Homes base is growing, so call load grows with it, and Airtel already runs speech recognition on contact-centre audio, so speech AI is not a new idea here. The 84% figure is from a February 2023 release.')
table(s,.6,1.85,[2.5,5.2],[['A person today','The agent in their place'],['Verifies the caller','Checks mobile and last 4 digits. Two tries at most'],['Checks the account','Reads data left and plan date from the account'],['Checks for an outage','Gives the cause and the fix time'],['Tests the line','Runs the test and reads out one self-fix step'],['Logs a ticket','Reads the summary, waits for a yes, then raises it'],['Passes the call on','Gives a two-line summary, then transfers']],.62,14)
text(s,8.75,1.85,4.0,.35,'Why now',14,True,RED)
text(s,8.75,2.2,4.0,.6,'6.76 lakh',32,True); text(s,8.75,2.82,4.0,.9,'Homes customers added in one quarter. More homes means more calls. (Airtel Q2 FY27 media release)',13,c=GR)
text(s,8.75,3.95,4.0,.6,'84%',32,True); text(s,8.75,4.57,4.0,1.1,'of contact-centre calls already pass through Airtel’s automated speech recognition. (Airtel press release, Feb 2023)',13,c=GR)
text(s,.6,6.4,12,.4,'Stays with people: recharges, plan changes, disputes, and anyone who asks for a human.',15,True)
# 4 Demo
s=slide(4,'Call it now: from “no internet” to a ticket in one call',
 'Open the link, allow the microphone, and follow the script on the right. If the room is loud, play the recording. Test the link in a private window before presenting.')
text(s,.6,1.85,5.6,.35,'Web-call link',14,True,RED)
L=cfg['web_call_link']; text(s,.6,2.2,5.6,.8,[[(L or 'Pending: added when the agent is live',{'u':L} if L else {})]],18,True,INK if L else GR)
text(s,.6,3.45,5.6,.35,'60-second recording',14,True,RED)
L=cfg['recording_link']; text(s,.6,3.8,5.6,.8,[[(L or 'Pending: recorded from a real web call',{'u':L} if L else {})]],18,True,INK if L else GR)
text(s,.6,5.05,5.6,.35,'Bolna agent ID',14,True,RED); text(s,.6,5.4,5.6,.4,cfg['agent_id'] or 'Pending',14)
table(s,6.7,1.85,[1.5,4.5],[['Try this','Test caller: Kiran'],['Mobile','91000 00204'],['Last 4','3388'],['Say','“No internet since morning”'],['Then','“No, still down” after the cable check'],['Then','“Yes” to the ticket summary'],['Listen for','A ticket ID, one character at a time']],.6,14)
text(s,6.7,6.25,6,.4,'Test data only. Please do not give real account details.',12,c=GR)
# 5 Flow
s=slide(5,'One call flow: it stops at the first cause it finds',
 'Read left to right for the happy path. Red boxes are the three edge cases. Verification failing twice ends in an offer of a human and no account details. Data used up skips the outage check and line test. An area outage skips the line test, and no ticket is raised unless the caller asks. At any point, asking for a human goes to Transfer Call.')
xs=[.45+i*1.57 for i in range(8)]; N=['Greet, ask mobile and last 4','Verify account','Data left?','Check outage','Run line test','Self-fix step','Read summary, get a clear yes','Raise ticket, read ID slowly']
text(s,.45,1.6,6,.35,'Happy path',14,True,GN)
hb=[box(s,x,2.0,1.3,1.15,n,12.5,W,INK,True,INK) for x,n in zip(xs,N)]
for i in range(7): arrow(s,hb[i],3,hb[i+1],1,INK)
E=[(1,'Fails twice','Share no account details. Offer a human'),(2,'0 GB left','Say data is used up and the plan date. No line test'),(3,'Outage: yes','Say the cause and fix time. No line test. Ticket only if asked')]
for i,h,d in E:
    w=1.45; q=box(s,xs[i]-.075,4.0,w,1.55,[[(h,{'b':True,'c':RED})],d],11.5,W,INK,False,RED); arrow(s,hb[i],2,q,0,RED)
q=box(s,xs[5]-.075,4.0,1.45,1.55,[[('Fixed',{'b':True,'c':GN})],'Close politely. No ticket'],11.5,W,INK,False,GN); arrow(s,hb[5],2,q,0,GN)
text(s,.45,3.72,1.35,1.0,'Three edge cases',14,True,RED)
h=box(s,.45,6.0,12.29,.62,[[('Human, at any point: ',{'b':True}),'the caller asks, verification fails twice, or a tool fails twice. Two-line summary, then Transfer Call']],14,INK,W)
# 6 Hood
s=slide(6,'Under the hood: the model talks, but only the tools supply facts',cfg['stack_notes'])
st=cfg['stack']
ca=box(s,.6,2.15,1.6,1.2,'Caller (web call or phone)',14,W,INK,True,INK)
a=box(s,2.95,2.15,2.2,1.2,[[('Speech to text',{'b':True})],st['stt']],13); m=box(s,5.65,2.15,2.2,1.2,[[('LLM',{'b':True})],st['llm']],13); v=box(s,8.35,2.15,2.2,1.2,[[('Text to speech',{'b':True})],st['tts']],13)
arrow(s,ca,3,a,1); arrow(s,a,3,m,1); arrow(s,m,3,v,1)
text(s,2.95,1.75,5,.35,'Bolna',14,True,RED)
text(s,10.7,2.15,2.1,1.2,'The reply plays back to the caller',13,c=GR,an=M.MIDDLE)
tl=[box(s,2.95+i*1.95,4.2,1.8,.75,n,13,W,INK,True,INK) for i,n in enumerate(['verify_account','check_outage','run_line_test','raise_ticket'])]
tr=box(s,10.95,4.2,1.8,.75,'Transfer Call',13,W,RED,True,RED)
bus=s.shapes.add_connector(CN.STRAIGHT,I(3.85),I(3.8),I(11.85),I(3.8)); bus.line.color.rgb=GR; bus.line.width=Pt(1.5)
k=s.shapes.add_connector(CN.STRAIGHT,I(6.75),I(3.35),I(6.75),I(3.8)); k.line.color.rgb=GR; k.line.width=Pt(1.5)
for q in tl+[tr]:
    x=q.left+q.width//2; k=s.shapes.add_connector(CN.STRAIGHT,x,I(3.8),x,I(4.2)); k.line.color.rgb=GR; k.line.width=Pt(1.5); e=etree.SubElement(k.line._get_or_add_ln(),qn('a:tailEnd')); e.set('type','triangle')
ap=box(s,2.95,5.45,7.65,.7,'Mesa sandbox API: accounts, outages, line test, tickets (mock data)',14,INK,W)
for q in tl:
    x=q.left+q.width//2; k=s.shapes.add_connector(CN.STRAIGHT,x,I(4.95),x,I(5.45)); k.line.color.rgb=GR; k.line.width=Pt(1.5); e=etree.SubElement(k.line._get_or_add_ln(),qn('a:tailEnd')); e.set('type','triangle')
box(s,10.95,5.45,1.8,.7,'Human agent',14,W,INK,True,INK); k=s.shapes.add_connector(CN.STRAIGHT,I(11.85),I(4.95),I(11.85),I(5.45)); k.line.color.rgb=GR; k.line.width=Pt(1.5); e=etree.SubElement(k.line._get_or_add_ln(),qn('a:tailEnd')); e.set('type','triangle')
text(s,.6,4.2,2.1,.75,'Tools',14,True,RED,an=M.MIDDLE); text(s,.6,5.45,2.1,.7,'Data and handoff',14,True,RED,an=M.MIDDLE)
text(s,.6,6.5,12,.4,cfg['fallback_line'],13,c=GR)
# 7 Proof
import statistics
names=['Happy path to ticket','Area outage','Data used up','Wrong last 4, twice','Unknown number','Says no to ticket','Asks for a human','Messy number','Slow tool','Tool fails','Off-topic','Repeat the ticket ID']
pf=[RES.get(str(i),{}).get('pass_fail','NOT RUN') for i in range(1,13)]; run=sum(p!='NOT RUN' for p in pf); ok=pf.count('PASS')
s=slide(7,cfg.get('proof_title') or (f'Proof: {ok} of {run} pack scenarios pass' if run else 'Proof: 12 pack scenarios, each logged as pass or fail'),cfg['proof_notes'])
rs=[['#','Scenario','Result']]
table(s,.6,1.85,[.5,2.7,1.15],rs+[[str(i+1),names[i],pf[i].replace('NOT RUN','Pending')] for i in range(6)],.55,13)
table(s,5.2,1.85,[.5,2.7,1.15],rs+[[str(i+1),names[i],pf[i].replace('NOT RUN','Pending')] for i in range(6,12)],.55,13)
text(s,9.9,1.85,2.9,.35,'Voice latency per turn',14,True,RED)
for j,(k,l) in enumerate((('latency_median','Median'),('latency_worst','Worst'))):
    text(s,9.9,2.25+j*1.15,2.9,.6,cfg[k] or 'Pending',30,True,INK if cfg[k] else GR); text(s,9.9,2.85+j*1.15,2.9,.3,l,13,c=GR)
text(s,9.9,4.65,2.9,1.0,cfg['latency_note'],12,c=GR)
text(s,.6,5.95,12,.8,cfg['proof_footer'],13,c=GR)
# 8 Business
s=slide(8,f'At base case it saves about {cr(b["save"])} a month and pays back in {b["payback"]:.1f} months (estimate)',
 f'Monthly saving = "no internet" calls x share completed without a human x (human cost - agent cost) - agent cost on calls handed over. Base: {b["scope"]:,.0f} x 50% x (Rs {b["human"]:.0f} - Rs {b["agent"]:.0f}) - {b["scope"]*.5:,.0f} x Rs {b["agent"]:.0f} = Rs {b["save"]:,.0f}. Payback = setup cost / monthly saving. Agent cost: Bolna account rate of 6 US cents a minute (voice 3.5, network 0.5, platform 2.0) x {bc.MIN} minutes x Rs 92. Break-even: the agent pays for itself once it completes {b["breakeven"]*100:.0f}% of calls. Low case assumes everything goes against us: payback then takes {lo["payback"]:.0f} months. Say that openly.')
text(s,.6,1.95,3.6,.35,'Cost per call',14,True,RED)
mx=b['human']; 
for j,(n,v,cc) in enumerate((('Human',b['human'],INK),('Agent',b['agent'],RED))):
    text(s,.6,2.4+j*.95,.9,.6,n,15,True,an=M.MIDDLE); box(s,1.5,2.4+j*.95,2.3*v/mx,.6,'',bg=cc); text(s,1.5+2.3*v/mx+.1,2.4+j*.95,1.0,.6,f'₹{v:.0f}',18,True,an=M.MIDDLE)
text(s,.6,4.35,4.2,.9,f'Break-even: the agent pays for itself once it completes {b["breakeven"]*100:.0f}% of calls without a human.',14)
rw=[['All estimates','Low','Base','High']]; X=[lo,b,hi]
rw+=[['“No internet” calls a month']+[lk(x['scope']) for x in X],['Completed without a human']+[f'{x["done"]*100:.0f}%' for x in X],['Human cost per call']+[f'₹{x["human"]:.0f}' for x in X],['Agent cost per call']+[f'₹{x["agent"]:.0f}' for x in X],['Monthly saving']+[cr(x['save']) for x in X],['One-time setup']+[cr(x['setup']) for x in X],['Payback']+[f'{x["payback"]:.1f} months' for x in X]]
T=table(s,5.1,1.95,[3.0,1.55,1.55,1.55],rw,.5,13)
text(s,.6,6.15,12.1,.7,[f'Agent cost: Bolna account rate, $0.06 a minute (Bolna dashboard, 23 Dec 2026) × {bc.MIN} minutes × ₹92 (estimate). Human cost: $6 to $8 an hour (SSGSERV, 2026) ÷ 4 to 6 calls an hour (estimate).','Monthly saving = calls completed × (human − agent cost) − agent cost on calls handed over.'],11.5,c=GR)
# 9 Risks
s=slide(9,'Three things could go wrong. Each has a control and a test',
 'These three are the failures that would hurt a customer most. Be open about the limit: the yes-check is a prompt rule, not a lock in the API. In production I would make the ticket API reject a request without a confirmation token.')
table(s,.6,1.85,[3.2,6.3,2.6],[['Risk','How the agent prevents it','Tests that check it'],
 ['It acts before the caller says yes','Reads the summary, asks “Shall I raise this ticket?” and waits. “Hmm”, silence or a question is not a yes. One ticket per yes','1, 6, E15, E20'],
 ['It invents data, or reads an ID too fast','Says only what a tool returned in this call. If it does not know, it says so. Ticket IDs are read one character at a time','2, 3, 10, 12'],
 ['A tool is slow or fails','A spoken line covers every tool call. On failure: “I don’t want to guess. Shall I connect you to a person?” Second failure: human','9, 10']],1.05,14).rows[0].height=I(.55)
text(s,.6,5.9,12.1,.6,'Limit to fix before scale: the yes-check is a prompt rule. In production the ticket API should also refuse a request without a confirmation.',14,True)
# 10 Pilot
s=slide(10,'The ask: a 4-week pilot in one city, decided by one number',
 f'The deciding metric is calls completed without a human and without a repeat call in 48 hours. 50% is the base case in the business model; break-even is {b["breakeven"]*100:.0f}%, so there is room for error. The safety rule overrides everything: one ticket without a clear yes pauses the pilot. All pilot numbers are proposals for you to adjust. Bengaluru is a suggestion.')
wk=[('Week 1','Connect live account, outage, line-test and ticket systems. Replace estimates with your data'),('Week 2','5% of “no internet” calls. Every call reviewed'),('Week 3','20% of calls. Fix the top failures'),('Week 4','20% of calls, no changes. Measure and decide')]
for i,(a1,d) in enumerate(wk):
    box(s,.6+i*3.08,1.85,2.88,.5,a1,15,INK,W,True); box(s,.6+i*3.08,2.35,2.88,1.2,d,13,LT,INK,al=A.LEFT)
text(s,.6,3.95,3.6,.35,'The metric',14,True,RED); text(s,.6,4.3,3.6,1.5,'Calls completed without a human, with no repeat call in 48 hours',16)
text(s,4.7,3.95,3.8,.35,'Go or no-go (proposal)',14,True,RED); text(s,4.7,4.3,3.8,1.9,[[('Go: ',{'b':True,'c':GN}),'50% or more in week 4'],[('No-go: ',{'b':True,'c':RED}),'below 50%'],[('Stop at once: ',{'b':True}),'any ticket raised without a clear yes']],16)
text(s,8.9,3.95,3.9,.35,'What I need from you',14,True,RED); text(s,8.9,4.3,3.9,1.9,['Approval for one city, Bengaluru','A named owner in customer support','API access and a human queue for transfers'],16)
P.save(f'{R}/deck/Airtel_Voice_Agent_Pitch.pptx'); print(len(P.slides),'slides')
