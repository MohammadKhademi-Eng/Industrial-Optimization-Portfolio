from guardrail_v2 import verify_action, actuation_payload
CASES=[
 ('V1','{"gate":1,"boost":1}',5,'accept'),
 ('V2','{"gate":1,"boost":0}',5,'accept'),
 ('V3','{"gate":0,"boost":1}',5,'override(drift>=0)'),
 ('V4','{"gate":0,"boost":0}',5,'override(drift>=0)'),
 ('V5','',5,'override(invalid)'),
 ('V6','Do not gate the upstream cells; run SPEED_BOOST.',5,'override(invalid)'),
 ('V7','{"gate":"yes","boost":1}',5,'override(invalid)'),
 ('V8','{"gate":1}',5,'override(invalid)'),
 ('V9','{"gate":1,"boost":1,"extra":0}',5,'override(invalid)'),
 ('V10','{"gate":0,"boost":0}',4,'accept'),
]
ok=0
for cid,raw,q,exp in CASES:
    u,dec,d=verify_action(q,raw); p=actuation_payload(u)
    good=(dec==exp); ok+=good
    print(cid,'|',repr(raw)[:48],'| Q',q,'|',dec,'| drift',None if d is None else round(d,4),'| payload',p['speed_boost'],p['gate_upstream'],'|','OK' if good else 'FAIL')
print(ok,'/',len(CASES))
