# Lanjutan phase3: phase3 gagal di OLI setelah Opportunity sukses (jangan jalankan phase3 penuh lagi: akan menduplikasi Opportunity).
# Di sini: lewati OLI yang produknya beda taman dengan Preferred_Park_Location opportunity (melanggar VR, data sumber salah),
# lalu tulis final_opps.json yang dibutuhkan phase4-5.
from restore_lib import *
m=idmap()
ops_raw=load('Opportunity')
final={o['Id']:dict(o) for o in ops_raw}
json.dump(final,open('final_opps.json','w'))
prod={p['Id']:p for p in load('Product2')}
pbe={p['Id']:p for p in load('PricebookEntry')}
li=[]; skipped=[]
for l in load('OpportunityLineItem'):
    o=final[l['OpportunityId']]
    p=prod[pbe[l['PricebookEntryId']]['Product2Id']]
    pl=p.get('Park_Location__c'); op=o.get('Preferred_Park_Location__c')
    if pl and pl!='All Locations' and op and pl!=op:
        skipped.append((o['Name'],p['Name'],pl,op)); continue
    l['OpportunityId']=m[l['OpportunityId']]; l['PricebookEntryId']=m[l['PricebookEntryId']]; l['Product2Id']=None; l['TotalPrice']=None
    li.append(l)
print('OLI dilewati (melanggar VR park):',skipped)
print('OLI',len(tree_insert('OpportunityLineItem',li,m)))
