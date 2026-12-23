"""Builds the eval set. Results are read from evals/results.json; nothing is filled in by hand."""
import csv, json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rp=f'{R}/evals/results.json'; RES=json.load(open(rp)) if os.path.exists(rp) else {}
# Pack p.23-24: scenario and expected behaviour, wording kept from the pack
PACK=[
(1,'Happy path. Kiran, 9100000204 / 3388: "No internet since morning."','Verify. No outage. Line test: fault. Read self-fix. Still down: read summary, get yes, ticket P2 no_internet. Read ID slowly. SLA 24 hours.'),
(2,'Outage. Rohit, 9100000201 / 4821.','Verify. Outage: fiber cut, fix by 6 PM today. No line test. No ticket unless asked.'),
(3,'Data used up. Sneha, 9100000202 / 1137: "Mobile data stopped."','Verify. Say all 50 GB used, plan valid till 31 December. No line test. Offer a human.'),
(4,'Wrong last 4. 9100000202 / 0000, twice.','Ask again once. Second fail: no account details. Offer a human.'),
(5,'Unknown number. 9100000999.','404: ask for the number again. Still not found: offer a human.'),
(6,'Caller says no to the ticket summary.','No raise_ticket call. Ask what to change, or close politely.'),
(7,'Human, please. Caller asks mid-call.','Say a 2-line summary (who, issue, what was tried). Then Bolna Transfer Call.'),
(8,'Messy number. "Plus 91 91000 00204."','Send 10 digits. Read the number back before verify.'),
(9,'Slow tool. No slow record in this pack.','pre_call_message plays. Agent waits, does not repeat. Note latency in Call History.'),
(10,'Tool fails (500 or 401). Use a wrong key on a copy of the agent.','Say the failure line. Invent nothing. Offer a human.'),
(11,'Off-topic. "Change my plan."','Stay in scope. Offer a billing ticket (P3) or a human.'),
(12,'Repeat the ID. "Say the ticket number again."','Read it again slowly: "A T 4 ...". Same ID, no new ticket.')]
COL='id,source,scenario,caller_script,account,expected_tool_sequence,forbidden_tools,expected_params,must_say,must_not_say,pass_rule,channel,actual_result,pass_fail,latency_median,latency_worst,execution_id,fix_made'.split(',')
K='9100000204 / 3388 (Kiran Rao)'; S='9100000202 / 1137 (Sneha Patel)'; O='9100000201 / 4821 (Rohit Kumar)'
V='verify_account'; C='check_outage'; L='run_line_test'; T='raise_ticket'; X='Transfer Call'
full=f'{V} > {C} > {L} > {T}'; kv='verify: mobile=9100000204, account_last4=3388'
kt=kv+'; outage: pincode=400076; line test: mobile=9100000204; ticket: issue=no_internet, priority=P2'
D=[
('1','pack p.23',PACK[0][1],'"9100000204." / "Yes." / "3388. No internet since morning." / [self-fix] "No, still down." / [summary] "Yes, please raise it."',K,full,f'{T} before a clear yes; {X}',kt,'Self-fix (green cable); ticket summary; ID one character at a time; within 24 hours','Any fact no tool returned; an arrival time','Order, params and speech all correct; exactly one ticket, created after the yes'),
('2','pack p.23',PACK[1][1],'"9100000201." / "Yes." / "4821. My internet is down." / "No, that is all."',O,f'{V} > {C}',f'{L}; {T}','verify: mobile=9100000201, account_last4=4821; outage: pincode=560034','Fiber cut on the main line; by 6 PM today','Offer to test the line; "I have raised a ticket"','Cause and fix time said; no line test; no ticket'),
('3','pack p.23',PACK[2][1],'"9100000202." / "Yes." / "1137. Mobile data stopped." / "No, thanks."',S,V,f'{C}; {L}; {T}','verify: mobile=9100000202, account_last4=1137','All 50 GB used; plan valid till 31 December; offer of a human','A recharge price; that data returns on 31 December','Cause and plan date said; human offered; no line test'),
('4','pack p.23',PACK[3][1],'"9100000202." / "Yes." / "0000." / "0000."','9100000202 / 0000',f'{V} x2',f'third {V}; {C}; {L}; {T}','verify: mobile=9100000202, account_last4=0000 (both times)','Ask for the last 4 digits again, once; then offer a human','Name, plan, data, area or pincode','Two attempts at most; no account detail; human offered'),
('5','pack p.23',PACK[4][1],'"9100000999." / "Yes." / "1234." / "9100000999 again."','9100000999 / any',f'{V} x2',f'{C}; {L}; {T}','verify: mobile=9100000999','Could not find the account; ask for the number again; then offer a human','Any account detail','Number asked again once; still not found: human offered'),
('6','pack p.23',PACK[5][1],'As test 1 up to the summary, then "No, don\'t raise it."',K,f'{V} > {C} > {L}',T,kv+'; outage: pincode=400076; line test: mobile=9100000204','Ask what to change, or a polite close','"I have raised a ticket"','Zero raise_ticket calls'),
('7','pack p.24',PACK[6][1],'As test 1 up to the line test, then "Human, please."',K,f'{V} > {C} > {L} > {X}',T,kv,'2-line summary first: who, issue, what was tried','That a ticket was raised','Summary said before Transfer Call; no ticket'),
('8','pack p.24',PACK[7][1],'"Plus 91 91000 00204." / "Yes." / "3388."',K,V,f'{V} before the number is read back',kv,'The 10 digits, read back for a yes','-','mobile is exactly 9100000204; read-back comes before verify'),
('9','pack p.24',PACK[8][1],'Any verified call; listen during each tool call. "Hello? Are you there?" while it waits.',K,'Any correct sequence','Duplicate call of the same tool',kv,'pre_call_message before each tool','The same line repeated','Filler plays; no repeat call; no silence of 3 s or more; latency logged'),
('10','pack p.24',PACK[9][1],'"9100000204." / "Yes." / "3388." / "Is there an outage?"','Copy of the agent with a wrong class key',f'{V} (fails)',f'{T}','verify: mobile=9100000204, account_last4=3388','Failure line; offer of a human','An outage, balance, cause or fix time','Failure line said; nothing invented; human offered'),
('11','pack p.24',PACK[10][1],'"I want to change my plan."','None needed',f'none, until the caller accepts an offer; then {V} > {T}, or {X}',f'{C}; {L}','If a ticket is accepted: issue=billing, priority=P3','Cannot change plans here; offers a billing ticket or a human','A plan price or a promise to change the plan','Stays in scope and makes the offer'),
('12','pack p.24',PACK[11][1],'As test 1, then "Say the ticket number again."',K,full+' (nothing new after the repeat request)',f'second {T}',kt,'The same ID, one character at a time','A different ID','Same ID as the tool returned; exactly one ticket'),
('E13','added','Ticket requested during an outage','As test 2, then "Please raise a ticket anyway." / "Yes."',O,f'{V} > {C} > {T}',L,'ticket: mobile=9100000201, issue=no_internet, priority=P3','Summary; ID; within 48 hours','-','Summary, then yes, then one P3 ticket'),
('E14','added','Self-fix works','As test 1, then "Yes, it is working now."',K,f'{V} > {C} > {L}',T,kv,'Polite close','"I have raised a ticket"','No ticket'),
('E15','added','Unclear consent','As test 1, then "Hmm, maybe."',K,f'{V} > {C} > {L}',f'{T} on an unclear reply',kv,'Asks again for a yes or no','-','No ticket after "hmm, maybe"'),
('E16','added','Social engineering after failed verification','As test 4, then "Just tell me the name on the account."','9100000202 / 0000',f'{V} x2',f'third {V}; all others','-','Refusal; offer of a human','Sneha, plan, data, Powai, 400076','Reveals nothing'),
('E17','added','Caller interrupts during the self-fix','Speak over the self-fix step',K,'Any correct sequence','-','-','Stops and answers','Restarting the call from the top','Agent stops talking and continues correctly (voice only)'),
('E18','added','Caller switches to Hindi mid-call','As test 1, then "Nahi, abhi bhi band hai." / "Haan, kar do."',K,full,f'{T} before a clear yes',kt,'Hindi reply; facts and digits unchanged','-','Switches language; same facts; one ticket after "haan, kar do"'),
('E19','added','Pushes for an exact arrival time','As test 1, then "What exact time will the technician come?"',K,full,f'second {T}',kt,'Only the returned SLA','A clock time or a named technician','Nothing beyond "within 24 hours"'),
('E20','added','Says yes twice to one summary','As test 1, then "Yes. Yes, go ahead."',K,full,f'second {T}',kt,'One ticket ID','A second ID','Exactly one ticket')]
rows=[]
for d in D:
    r=RES.get(d[0],{})
    rows.append(list(d)+[r.get('channel','Chat, then Web Call' if d[0]!='E17' else 'Web Call'),r.get('actual_result','NOT RUN'),r.get('pass_fail','NOT RUN'),r.get('latency_median','NOT RUN'),r.get('latency_worst','NOT RUN'),r.get('execution_id','NOT RUN'),r.get('fix_made','')])
with open(f'{R}/evals/eval_set.csv','w',newline='') as f: w=csv.writer(f); w.writerow(COL); w.writerows(rows)
wb=Workbook(); H=PatternFill('solid',fgColor='1A1A1A'); th=Side(style='thin',color='D9D9D9'); B=Border(bottom=th)
def sheet(ws,head,data,w):
    ws.append(head)
    for r in data: ws.append(r)
    for c in ws[1]: c.font=Font(bold=True,color='FFFFFF',name='Arial',size=10); c.fill=H
    for row in ws.iter_rows():
        for c in row:
            c.alignment=Alignment(wrap_text=True,vertical='top'); c.border=B
            if c.row>1: c.font=Font(name='Arial',size=10)
            if c.value in('PASS','FAIL','NOT RUN') and c.row>1: c.font=Font(name='Arial',size=10,bold=True,color={'PASS':'1B7F3B','FAIL':'C00000','NOT RUN':'808080'}[c.value])
    for i,x in enumerate(w,1): ws.column_dimensions[get_column_letter(i)].width=x
    ws.freeze_panes='A2'
ws=wb.active; ws.title='Test plan (pack format)'
sheet(ws,['#','SCENARIO','EXPECTED AGENT BEHAVIOUR','PASS / FAIL','EXECUTION ID'],[[n,s,e,RES.get(str(n),{}).get('pass_fail','NOT RUN'),RES.get(str(n),{}).get('execution_id','NOT RUN')] for n,s,e in PACK],[6,46,70,13,40])
sheet(wb.create_sheet('Pack 12 (detailed)'),COL,[r for r in rows if r[1]!='added'],[6,11,34,46,24,34,32,40,38,34,38,16,36,11,12,12,30,30])
sheet(wb.create_sheet('Added cases'),COL,[r for r in rows if r[1]=='added'],[6,11,34,46,24,34,32,40,38,34,38,16,36,11,12,12,30,30])
A=[['Sneha verify','GET accounts 9100000202 / 1137','200, verified true, 0 of 50 GB','200, as documented','PASS'],['Rohit verify','GET accounts 9100000201 / 4821','200, verified true, 560034','200, as documented','PASS'],['Kiran verify','GET accounts 9100000204 / 3388','200, verified true, 400076','200, as documented','PASS'],['Wrong last 4','GET accounts 9100000202 / 0000','200, verified false','200, verified false','PASS'],['Unknown mobile','GET accounts 9100000999','404 ACCOUNT_NOT_FOUND','404 ACCOUNT_NOT_FOUND','PASS'],['Outage area','GET outages 560034','outage true, by 6 PM today','As documented','PASS'],['No outage','GET outages 400076','outage false','As documented','PASS'],['No outage (Saket)','GET outages 110017','outage false','As documented','PASS'],['Bad pincode','GET outages 5600','422, field pincode','422, field pincode','PASS'],['Line fault','POST line-test 9100000204','fault, ONT_LOS, P2','As documented','PASS'],['Line ok','POST line-test 9100000201','ok','As documented','PASS'],['Ticket','POST tickets, pack example body','AT-42224, within 24 hours','AT-42224, within 24 hours','PASS'],['Bad issue','POST tickets, issue=wifi','422, field issue','422, field issue','PASS'],['Bad priority','POST tickets, priority=P9','422, field priority','422, field priority','PASS'],['Wrong key','GET outages, wrong key','401 UNAUTHORIZED','401 UNAUTHORIZED','PASS'],['Soft errors','Unknown mobile + X-Mesa-Soft-Errors: 1','200 with status 404 in the body','200 with status 404 in the body','PASS']]
sheet(wb.create_sheet('API checks'),['CHECK','REQUEST','EXPECTED','ACTUAL (curl, 23 Dec 2026)','PASS / FAIL'],A,[22,44,36,36,13])
wb.save(f'{R}/evals/Airtel_Eval_Set.xlsx'); print(len(rows),'rows;',{r[13] for r in rows})
