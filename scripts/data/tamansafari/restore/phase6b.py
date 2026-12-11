# Quota saja (phase6 penuh sudah memasukkan Event & Task; jangan dijalankan ulang penuh).
from restore_lib import *
m=idmap()
ft=query("SELECT Id FROM ForecastingType WHERE DeveloperName='OpportunityRevenue'")[0]['Id']
q=load('ForecastingQuota')
for r in q:
    r['QuotaOwnerId']=m[r['QuotaOwnerId']]; r['ForecastingTypeId']=ft
print('Quota',len(tree_insert('ForecastingQuota',q,m)))
