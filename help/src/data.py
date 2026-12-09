import datetime, json
now=datetime.datetime(2026,12,14,10,30)   # a Monday; the harness freezes the browser clock here
TZ=datetime.timezone(datetime.timedelta(hours=-6))
def at(d,h=9,mi=0):return (now.replace(hour=h,minute=mi,second=0,microsecond=0,tzinfo=TZ)+datetime.timedelta(days=d)).isoformat()
def day(d):return (now+datetime.timedelta(days=d)).strftime('%Y-%m-%d')
C1={'id':'c1','name':'Sample Windows & Doors','street':'1200 Example Ave','city':'Dallas','state':'TX','zip':'75201','country':'USA','phone':'+1 214-555-0100','notes':'','created_at':at(-40)}
C2={'id':'c2','name':'Example Glass Co.','street':'88 Demo Street','city':'Tampa','state':'FL','zip':'33602','country':'USA','phone':'+1 813-555-0142','notes':'','created_at':at(-20)}
C3={'id':'c3','name':'Northside Facades (sample)','street':'410 Test Road','city':'Atlanta','state':'GA','zip':'30303','country':'USA','phone':'+1 404-555-0177','notes':'','created_at':at(-9)}
def co(c,*k):return {x:c[x] for x in (k or ('name',))}
U_C={'id':'u1','role':'customer','full_name':'Maria Lopez','email':'maria.lopez@samplewindows.com','phone':'+1 214-555-0101','company_id':'c1','companies':{'name':C1['name']},'disabled_at':None}
U_T={'id':'t1','role':'tech','full_name':'Alex Rivera','email':'alex.rivera@ozmachineusa.com','phone':'+1 305-555-0110','company_id':None,'companies':None,'disabled_at':None}
U_S={'id':'s1','role':'staff','full_name':'Dana Brooks','email':'dana.brooks@ozmachineusa.com','phone':'+1 305-555-0120','company_id':None,'companies':None,'disabled_at':None}
U_A={'id':'a1','role':'admin','full_name':'Jordan Lee','email':'jordan.lee@ozmachineusa.com','phone':'+1 305-555-0130','company_id':None,'companies':None,'disabled_at':None}
U_T2={'id':'t2','role':'tech','full_name':'Chris Morgan','email':'chris.morgan@ozmachineusa.com','phone':'','company_id':None,'companies':None,'disabled_at':None}
U_C2={'id':'u2','role':'customer','full_name':'Tom Becker','email':'tom.becker@exampleglass.com','phone':'','company_id':'c2','companies':{'name':C2['name']},'disabled_at':None}
def M(i,c,model,serial,inst,loc,yr=2026):return {'id':i,'company_id':c['id'],'model_id':model,'serial_no':serial,'production_year':yr,'install_date':inst,'location_note':loc,'status':'active','qr_code':'QR'+i.upper(),'voltage':'220V 3P 60 Hz','companies':{'name':c['name']},'created_at':at(-30)}
MACH=[M('m1',C1,'GEMINI_V_SA','041/250117',day(-26),'Line 1, next to the profile rack'),M('m2',C1,'GALAXY_II','033/250902',day(-26),'Line 1'),M('m3',C1,'ORBIT_III','029/250411',day(-26),'Cleaning cell'),
      M('m4',C2,'GARNET_XS4','052/250033',day(-12),'CNC bay'),M('m5',C3,'ALCOR_IV','061/260004',day(4),'Hall B')]
def D(i,model,kind,title,lang='en',ver='Rev. 2 – 2026'):return {'id':i,'model_id':model,'machine_id':None,'kind':kind,'title':title,'lang':lang,'version':ver,'serial_from':None,'serial_to':None,'storage_path':model+'/'+i+'.pdf','is_current':True,'created_at':at(-15)}
DOCS=[D('d1','GEMINI_V_SA','user_manual','GEMINI V SA – User manual'),D('d2','GEMINI_V_SA','operator_manual','GEMINI V SA – Operator manual'),D('d3','GEMINI_V_SA','pneumatic_diagram','GEMINI V SA – Pneumatic schematic','en-es',''),D('d4','GEMINI_V_SA','spare_parts_list','GEMINI V SA – Spare parts list'),
      D('d5','GALAXY_II','user_manual','GALAXY II – User manual'),D('d6','GALAXY_II','pneumatic_diagram','GALAXY II – Pneumatic schematic','en-es',''),D('d7','GALAXY_II','electrical_diagram','GALAXY II – Electrical diagram','en',''),D('d8','GALAXY_II','spare_parts_list','GALAXY II – Spare parts list'),
      D('d9','ORBIT_III','user_manual','ORBIT III – User manual'),D('d10','ORBIT_III','pneumatic_diagram','ORBIT III – Pneumatic schematic','en-es',''),
      D('d11','GARNET_XS4','user_manual','GARNET XS4 – User manual'),D('d12','GARNET_XS4','electrical_diagram','GARNET XS4 – Electrical diagram','en',''),D('d13','ALCOR_IV','user_manual','ALCOR IV – User manual'),D('d14','ALCOR_IV','electrical_diagram','ALCOR IV – Electrical diagram','en','')]
def V(i,c,typ,d,h,days,tech,mids,status='scheduled',notes='',off=None):return {'id':i,'company_id':c['id'],'visit_type':typ,'starts_at':at(d,h),'duration_min':480,'days':days,'off_days':off or [],'tech_id':tech,'status':status,'notes':notes,'machine_ids':mids,'report_id':None,'request_id':None,'created_by':'s1','created_at':at(-10),'updated_at':at(-10),'companies':co(c,'name','street','city','state','zip','phone')}
VIS=[V('v1',C1,'service',0,9,1,'t1',['m1'],notes='Saw blade motor makes noise; bring a spare belt'),
     V('v2',C3,'installation',3,8,7,'t1',['m5'],notes='New ALCOR IV: unloading on day 1',off=[day(5),day(6)]),
     V('v3',C2,'training',9,10,2,'t2',['m4'],notes='Operator training, 4 people'),
     V('v4',C1,'preventive_maintenance',22,9,1,None,['m1','m2','m3'])]
def R(i,no,c,typ,d,status,tech,visit=None,**k):
    r={'id':i,'report_no':no,'company_id':c['id'],'visit_type':typ,'visit_date':day(d),'status':status,'tech_id':tech,'visit_id':visit,'request_id':None,'companies':{'name':c['name']},'created_at':at(d),'updated_at':at(d),
       'arrived_at':None,'left_at':None,'scheduled_time':None,'customer_contact':'','customer_phone':'','customer_email':'','other_techs':'','reported_problem':'','work_done':'','warranty':False,'billable':False,'cause':'','open_items':'','recommendations':'','training_given':'',
       'daily_log':[],'customer_signer':None,'signed_at':None,'customer_sign_path':None,'tech_sign_path':None,'pdf_path':None,'revised_at':None,'service_report_machines':[],'service_report_parts':[]}
    r.update(k);return r
REP=[R('r1',260001,C1,'installation',-26,'submitted','t1',customer_contact='Maria Lopez',customer_email=U_C['email'],reported_problem='Installation and commissioning of three machines',customer_signer='Maria Lopez',signed_at=at(-24,16),pdf_path='c1/reports/SR-260001.pdf',
       daily_log=[{'d':day(-26),'h':8,'t':'Unloaded and positioned GEMINI V SA, GALAXY II and ORBIT III. Levelled the saw.'},{'d':day(-25),'h':8,'t':'Power and air connected. First cuts, angle calibration, copy router templates set.'},{'d':day(-24),'h':6,'t':'Operator training for 3 people. Test production of 12 frames.'}],
       service_report_machines=[{'report_id':'r1','machine_id':'m1','checklist':[],'notes':''},{'report_id':'r1','machine_id':'m2','checklist':[],'notes':''},{'report_id':'r1','machine_id':'m3','checklist':[],'notes':''}],
       service_report_parts=[{'id':'p1','report_id':'r1','part_no':'OZ-52010','description':'Saw blade Ø 550 mm, 120 teeth','qty':1,'machine_id':'m1','source':'used_from_stock','note':''}]),
     R('r2',260002,C1,'service',0,'draft','t1','v1',customer_contact='Maria Lopez',customer_phone='+1 214-555-0101',customer_email=U_C['email'],reported_problem='Saw blade motor makes noise on the moving head.',arrived_at=at(0,9,5),scheduled_time='09:00',billable=True,
       daily_log=[{'d':day(0),'h':3,'t':'Checked the moving head. Drive belt worn and loose: replaced the belt, set the tension, test cuts at 45° and 90°.'}],
       service_report_machines=[{'report_id':'r2','machine_id':'m1','checklist':[{'head':'Safety'},{'item':'Emergency stops and guards','sec':'Safety','res':'OK','note':''},{'item':'Two-hand start buttons','sec':'Safety','res':'OK','note':''},{'head':'Cutting unit'},{'item':'Saw blades: condition and tightness','sec':'Cutting unit','res':'OK','note':''},{'item':'Drive belts and tension','sec':'Cutting unit','res':'Replaced','note':'moving head belt'},{'item':'Clamps hold the profile','sec':'Cutting unit','res':'Adjusted','note':''},{'head':'Air and lubrication'},{'item':'Air unit: filter, water trap, oil','sec':'Air and lubrication','res':'OK','note':''},{'item':'Linear guides lubricated','sec':'Air and lubrication','res':'','note':''}],'notes':'Belt replaced; noise gone.','readings':{'air_psi':'100','voltage':'218 V'}}],
       service_report_parts=[{'id':'p2','report_id':'r2','part_no':'OZ-31144','description':'Drive belt, moving head','qty':1,'machine_id':'m1','source':'used_from_stock','note':''},{'id':'p3','report_id':'r2','part_no':'','description':'Chip extraction hose, 4 in','qty':2,'machine_id':'m1','source':'requested','note':'customer asks for a price'}])]
REQ=[{'id':'q1','company_id':'c1','kind':'service','subject':'Saw blade motor makes noise','details':'Moving head, since Monday. No error on the screen.','status':'in_progress','machine_id':'m1','created_by':'u1','assigned_to':None,'photo_paths':['c1/requests/a.jpg'],'created_at':at(-2),'notified_at':at(-2),'companies':{'name':C1['name']},'request_items':[]},
     {'id':'q2','company_id':'c1','kind':'spare_parts','subject':'Spare parts for GALAXY II','details':'','status':'quoted','machine_id':'m2','created_by':'u1','assigned_to':None,'photo_paths':[],'created_at':at(-12),'notified_at':at(-12),'companies':{'name':C1['name']},'request_items':[{'id':1,'request_id':'q2','part_no':'OZ-20417','description':'Milling cutter 5 mm','qty':4},{'id':2,'request_id':'q2','part_no':'','description':'Template, handle hole','qty':1}]},
     {'id':'q3','company_id':'c2','kind':'training','subject':'Training for two new operators','details':'GARNET XS4, second shift.','status':'new','machine_id':'m4','created_by':'u2','assigned_to':None,'photo_paths':[],'created_at':at(-1),'notified_at':at(-1),'companies':{'name':C2['name']},'request_items':[]}]
ACC=[{'id':'ar1','full_name':'Priya Nair','company_name':'Lakeview Storefronts (sample)','email':'priya.nair@lakeview.example','phone':'+1 312-555-0166','note':'We run a GEMINI IV SA since 2024','status':'pending','created_at':at(-1)}]
REC=[{'id':'h1','machine_id':'m1','kind':'installation','summary':'Installation and commissioning','details':'Service report SR-260001 · Alex Rivera','done_on':day(-24),'tech_id':'t1','report_id':'r1','created_at':at(-24)},
     {'id':'h2','machine_id':'m1','kind':'training','summary':'Operator training, 3 people','details':'','done_on':day(-24),'tech_id':'t1','report_id':'r1','created_at':at(-24)}]
SRM=[{'report_id':'r1','machine_id':m,'service_reports':{'id':'r1','report_no':260001,'visit_type':'installation','visit_date':day(-26),'status':'submitted','pdf_path':'c1/reports/SR-260001.pdf'}} for m in ('m1','m2','m3')]
def base():
    return {'companies':[dict(c,machines=[{'count':sum(1 for m in MACH if m['company_id']==c['id'])}]) for c in (C1,C2,C3)],'machines':json.loads(json.dumps(MACH)),'documents':json.loads(json.dumps(DOCS)),'profiles':[U_C,U_C2,U_T,U_T2,U_S,U_A],
      'service_visits':json.loads(json.dumps(VIS)),'service_reports':json.loads(json.dumps(REP)),'requests':json.loads(json.dumps(REQ)),'request_items':[],'access_requests':json.loads(json.dumps(ACC)),'service_records':json.loads(json.dumps(REC)),
      'machine_photos':[],'checklist_templates':[{'id':'k1','visit_type':'service','model_id':None,'title':'Service checklist','is_current':True,'items':['## Safety','Emergency stops and guards','Two-hand start buttons','## Cutting unit','Saw blades: condition and tightness','Drive belts and tension','Clamps hold the profile','## Air and lubrication','Air unit: filter, water trap, oil','Linear guides lubricated']}],'app_settings':[],'service_report_machines':json.loads(json.dumps(SRM)),'service_report_parts':[],'report_parts_mail':[],'document_downloads':[],'visit_reminders':[]}

def for_customer(d,cid='c1'):
    d['machines']=[m for m in d['machines'] if m['company_id']==cid];mods={m['model_id'] for m in d['machines']}
    d['documents']=[x for x in d['documents'] if x['model_id'] in mods]
    d['service_visits']=[v for v in d['service_visits'] if v['company_id']==cid]
    d['service_reports']=[r for r in d['service_reports'] if r['company_id']==cid and r['status']=='submitted']
    d['requests']=[r for r in d['requests'] if r['company_id']==cid];d['companies']=[c for c in d['companies'] if c['id']==cid];d['access_requests']=[]
    return d
def for_machine(d,mid):
    m=[x for x in d['machines'] if x['id']==mid][0]
    d['documents']=[x for x in d['documents'] if x['model_id']==m['model_id']];d['service_records']=[x for x in d['service_records'] if x['machine_id']==mid]
    d['service_report_machines']=[x for x in d['service_report_machines'] if x['machine_id']==mid];return d
def for_company(d,cid):
    d['machines']=[m for m in d['machines'] if m['company_id']==cid];d['profiles_all']=d['profiles']
    return d
