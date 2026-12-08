from pathlib import Path
import csv,json,collections,hashlib
from datetime import datetime
r=Path(__file__).resolve().parents[1];s=r/'sources'
def read(name):
 with (s/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
a=read('Drive_booking-flow.csv');u=read('Drive_users.csv');b=read('Drive_unattributed.csv');status=json.loads((s/'Drive_extraction-status.json').read_text(encoding='utf8'))
events={}
for et in sorted({x['eventType'] for x in a}):
 q=[x for x in a if x['eventType']==et]
 events[et]={'records':len(q),'accounts':len({x['userId'] for x in q if x['userId']}),'attempts':len({x['bookingAttemptId'] for x in q if x['bookingAttemptId']})}
f=[x for x in a if x['eventType']=='booking_confirm_fail'];ok=[x for x in a if x['eventType']=='booking_confirm_success'];fa={x['userId'] for x in f};su={x['userId'] for x in ok}
later=[v for v in sorted(fa&su) if min(datetime.fromisoformat(x['occurredAt']) for x in f if x['userId']==v)<max(datetime.fromisoformat(x['occurredAt']) for x in ok if x['userId']==v)]
ex=[{k:x[k] for k in ['userId','bookingAttemptId','eventType','occurredAt','errorCode']} for x in a if x['userId']==later[0] and x['eventType'] in ['booking_confirm_fail','booking_confirm_success']]
report={'run':status['runId'],'status':status,'records':len(a),'collections':dict(collections.Counter(x['collection'] for x in a)),'event_types':events,'users':len(u),'fail_errors':dict(collections.Counter(x['errorCode'] for x in f)),'failed_accounts':len(fa),'failed_then_succeeded_accounts':len(later),'failed_without_success_record_accounts':len(fa-su),'unknown_count':len(b),'unknown_collections':dict(collections.Counter(x['collection'] for x in b)),'unknown_missing_user':sum(not x['userId'] for x in b),'unknown_missing_attempt':sum(not x['bookingAttemptId'] for x in b),'example':ex,'sha256':{n:hashlib.sha256((s/n).read_bytes()).hexdigest() for n in ['Drive_booking-flow.csv','Drive_users.csv','Drive_unattributed.csv','Drive_extraction-status.json']}}
assert len(a)==status['matchedCount']==1863 and len(b)==status['unknownCount']==453
assert len(events)==18 and len(report['collections'])==6 and sum(report['collections'].values())==1863
assert len(u)==44 and events['queue_enter']['attempts']==56
assert events['booking_confirm_request']['records']==events['booking_confirm_success']['records']+events['booking_confirm_fail']['records']==79
assert report['fail_errors']=={'SEAT_SOLD':37} and len(later)==27 and len(fa)==29 and len(fa-su)==2
assert all(not x['userId'] and not x['bookingAttemptId'] and x['eventId'] for x in b)
assert collections.Counter(x['eventType'] for x in a if x['collection']=='unclassified_events')=={'prevention_evaluated':277,'ticketing_action_received':261}
(r/'build/data-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('CSV audit passed: source totals, 18 types, unique accounts/attempts, all failure codes, subsequent success and unknown linkage.')
