# Task: Deploy App "Taman Safari" + Data Demo ke Org `des26-sdo`

Disusun: 10 Des 2026 · Sumber: isi folder `TamanSafariNew-deploy-main` · Status: **belum ada yang dideploy**

> **Cek dulu alias org.** `sf org list` di mesin ini hanya punya **`des26-sdo`** (`alek.desember2026@sdo.demo`), tidak ada `des26-sdo`.
> Kalau yang dimaksud `des26-sdo`, ganti semua `des26-sdo` di file ini (find & replace). Alias **harus ditulis literal** di setiap
> perintah `sf` karena hook `.claude/hooks/guard_sf_org.py` membaca `-o <alias>` apa adanya (`-o $ORG` akan diblokir).

---

## Ringkasan apa yang dibangun

Satu Lightning App **Taman Safari** (`CustomApplication Taman_Safari`) untuk demo B2B sales Taman Safari Indonesia:

| Modul | Isi |
|---|---|
| Pipeline B2B | Record Type Taman Safari (Account, Partner Account, Contact, Lead, Opportunity), business process Opportunity, Lightning page Lead/Opportunity/Contact |
| Termin pembayaran | Object `Taman_Payment__c` (master-detail ke Opportunity), roll-up & formula di Opportunity, trigger `OpportunityPaymentTrigger` + `OpportunityPaymentScheduler`, 3 validation rule |
| Validasi produk | `Product2.Park_Location__c`, `Opportunity.Preferred_Park_Location__c`, VR `Product_Must_Match_Park_Location`, VR wajib produk / PO / loss reason |
| Quote | VF `QuoteTemplatePDF` + `QuoteTemplatePDFPreview`, approval process diskon `Quote_Discount_Approval`, letterhead |
| Afiliasi | `Affiliate_Code__c`, `Commission_Statement__c`, `Redemption__c`, LWC `affiliateCommissionSummary`, `guestRedeemVoucher`, Flow `Request_New_Affiliate_Code`, `Redeem_Affiliate_Voucher` |
| Geo check-in | Folder `checkin-feature/` (CheckInService, 8 LWC, 26 field Activity/Lead/Account, Event RT `Geolocation`) |
| Report | `Hall_of_Fame_Sales` + dashboard `Hall_of_Fame_Sales_Dashboard` |
| Opsional | Portal partner Experience Cloud `Taman_Safari1`, Collaborative Forecast + quota, Knowledge |

Data demo (dari `backup/TamanSafari-BACKUP-20261022/data/*.clean.json` + `data/`): 20 Account, 19 Contact, 8 Lead, 15 Product2,
45 PricebookEntry, 25 Opportunity (pipeline Rp 3,13 M), 45 OpportunityLineItem, 57 Taman_Payment__c, 29 Event, 23 Task, 6 ForecastingQuota,
6 partner Account, 13 Affiliate_Code__c, 7 Commission_Statement__c, 13 Redemption__c.

---

## Perubahan yang sudah dilakukan (10 Des 2026)

- Target org: `des26-sdo` (Enterprise Edition, bukan sandbox, trial s/d 4 Jan 2027). Alias sudah di `allowed-orgs.txt`.
- **`Payment__c` diganti `Taman_Payment__c`** di seluruh source, manifest, dan script restore. Alasan: org sudah punya `Payment__c` dengan skema lain berisi 2 record (PAY-00000, PAY-00001) yang **tidak boleh dihapus**. Nama file backup `Payment__c.clean.json` tetap dipakai sebagai nama file. Dokumen lama di `output/` tidak diubah.
- Label object `Taman_Payment__c` = "Taman Payment".
- User dibuat: manager (`team.lead.demo@des26.sdo.demo`) dan sales rep (`sales.user.demo@des26.sdo.demo`).
- Record type (6 file: Account ×2, Contact, Lead, Opportunity, Event Geolocation) **semua blok `picklistValues` dihapus**. Dry-run pertama gagal karena global value set `Gender` dan `MaritalStatus` tidak boleh dipakai di record type. Nilai picklist sekarang mengikuti field standar org tujuan; batasi nilai per record type secara manual di Setup bila perlu.
- Dry-run `1-skema.xml` terhadap `des26-sdo`: **Succeeded, 240/240 komponen, 0 error**.

## Status terakhir (10 Des 2026)

- [x] Fase 2 — skema terdeploy (`0AfgL00000hKgFFSA0`, 240/240).
- [x] Fase 3 — kode terdeploy (`0AfgL00000hK5FiSAK`, 33/33). Test ulang setelah permission set: `707gL00001jZ1Lx` → **37/37 lulus (100%)**. Coverage: `OpportunityPaymentScheduler` 98%, `CheckInService` 82%, `Geolocation_Controller` 76%, `QuoteTemplatePDFController` 91%, `GuestRedeemVoucherController` 94%, `AffiliateCommissionSummaryController` 93%, `OpportunityPaymentTrigger` 100%, **`geoapifyController` 54% (di bawah 75%, perlu test tambahan bila deploy ke production)**.
- [x] Fase 4 — `3-app.xml` terdeploy (`0AfgL00000hJtWMSA0`, 35/35). Layout standar `Event-Event`, `Product2-Product`, `Quote-Quote`, `QuoteLineItem` **tidak** ikut (agar tidak menimpa layout org).
- [x] Permission set di-assign: admin (5 set); manager (`Opportunity_Payment_Access`, `Geo_Check_In_Access`, `Taman_Safari_Field_Access`, `Forecast_Access`); sales rep (3 set tanpa `Forecast_Access`). `Taman_Safari_Admin_Access` **sengaja tidak** diberikan ke user demo (berisi hak admin).
- [x] Role: manager → `Taman Safari Sales Manager`, rep → `Taman Safari Sales Rep`.
- Perubahan tambahan: owner dashboard & approver approval process diganti ke `alek.desember2026@sdo.demo`; 11 field Visit/Geo dihapus dari `Taman_Safari_Field_Access`; 131 entry field SDO dihapus dari `Taman_Safari_Field_Access` (bukan field Taman Safari).
- [x] Fase 5 — load data (10 Des 2026). Hasil di org (dicek ulang):
  - Account Taman Safari 19, Account Partner 6, Contact 19, Lead 8, Product2 **11** (bukan 15: hanya yang dipakai pricebook B2B), PricebookEntry B2B 11 (+11 standard)
  - Opportunity 25 (stage: Qualification 2, Discovery 5, Proposal/Quote 8, Negotiation 7, Closed Won 3), total **Rp 3.079.500.000** (= backup; angka Rp 3.129.500.000 di `12-seed-data.md` keliru)
  - OpportunityLineItem **44** (dari 45): 1 dilewati karena melanggar VR park — "Angin Riboet, PT - Team Building - Taman Safari Bogor" memakai tiket Prigen di data backup. Perlu diperbaiki manual bila mau.
  - Taman_Payment__c **57** (dibuat trigger, nominal/tanggal/status = backup)
  - Event 29, Task 23 (3 task tanpa WhatId karena relasi tidak terpetakan)
  - Affiliate_Code__c 13, Commission_Statement__c 7, Redemption__c 13
  - Payment__c lama tetap **2** record (tidak disentuh)
  - ForecastingQuota **6** (setelah langkah di bawah).

## Penyelesaian tambahan (10 Des 2026, atas persetujuan "semua kerjakan")

- [x] **Forecasting type `OpportunityRevenue` diaktifkan** (`active=true`, hanya blok itu; `enableForecasts` sudah true di org). Deploy settings: ID `0AfgL00000hKIeOSAW`.
- [x] Rep `sales.user.demo` mendapat `Forecast_Access`; `ForecastEnabled=true` untuk manager & rep (admin sudah true).
- [x] Quota: 6 record (rep Rp 500 jt/bln, manager Rp 1 M/bln, Okt–Des 2026).
- [x] Line item **Angin Riboet** ditambahkan: produk "Tiket Masuk Taman Safari Bogor" (sesuai `12-seed-data.md`), qty 100, harga Rp 180.000 (harga backup, agar total = Amount opp Rp 18.000.000; harga list Bogor Rp 200.000). Opportunity sekarang 44+1 = **45 line item**.
- [x] Verifikasi read-only: 6 validation rule Opportunity aktif; app `Taman_Safari`, report & dashboard `Hall of Fame Sales` ada; trigger `OpportunityPaymentTrigger` membuat 57 termin.
- Belum bisa diverifikasi dari sini: geo check-in (butuh GPS/HTTPS di perangkat), tampilan layout di browser, rollup forecast manager.
- 3 task tanpa WhatId (relasi tidak terpetakan) — dibiarkan.
- [x] Role `Taman Safari Sales Manager` → `ForecastUserId` = manager (`005gL00000S2ITlQAN`), sesuai `seed_tamansafari_demo.apex`.

### Portal partner & Knowledge (10 Des 2026)
- [x] **Portal partner** terdeploy (`0AfgL00000hLNAXSA4`, 4/4): network `Taman Safari` **Live** (path `tamansafari`), site `Taman_Safari` **Active**, Experience Bundle `Taman_Safari1`.
  - Keputusan keamanan: di backup, **Chatter guest, akses file guest, dan visibilitas anggota guest aktif**. Sempat saya matikan; atas permintaan Alek **diaktifkan kembali** (deploy ulang network). Akses data guest tetap bergantung pada profil guest site, yang tidak ikut deploy dan perlu ditinjau di Setup.
  - `demo.me@sdo.com` (email pengirim, site admin, pemilik record guest) diganti ke `alek.desember2026@sdo.demo`. Email pengirim perlu terverifikasi di org bila dipakai untuk email.
  - Profil guest/site tidak ikut deploy; akses anonim ditentukan Setup.
  - **Akses guest aktif (10 Des 2026, pilihan Alek: opsi 1).** Permission set `Taman_Safari_Guest_Redeem_Access` di-assign ke guest user site, lalu site di-publish (`sf community publish`). Beranda `https://pt1796376088542.my.site.com/tamansafari/s/` terbuka tanpa login (dicek dengan curl).
  - Uji redeem guest (10 Des 2026): `RINABALI01` berhasil setelah dibuat Account acuan **"Retail Customer - Voucher Redemption"** (wajib ada untuk `GuestRedeemVoucherController`, tidak ada di backup). Hasil: Opportunity `Redeem - RINABALI01 - 2026-12-10` Closed Won Rp 800.000 + Redemption Accrued, komisi Rp 80.000 (booking uji `TEST-RINABALI01-001`, data uji).
  - **Rollback (10 Des 2026, permintaan Alek):** Redemption dan Opportunity uji `TEST-RINABALI01-001` dihapus (line item ikut). Redemption kembali 13, kode `RINABALI01` tetap Active. Account acuan "Retail Customer - Voucher Redemption" **dibiarkan** karena wajib untuk redeem berikutnya.
  - **User test login portal (10 Des 2026):** akun **Rina Travel Bali** diaktifkan sebagai partner; Contact + user `test.mitra.rina@des26.sdo.demo` (profil Partner Community User, email Alek) + permission set `Taman_Safari_Affiliate_Portal_View`. Password diset Alek sendiri lewat email reset (`System.resetPassword`), bukan diketik Claude.
  - **Risiko yang diterima Alek:** permission set itu memberi guest baca Account, Contact, Affiliate Code (+ create Opportunity & Redemption). OWD eksternal Account/Contact = `Read`, jadi pengunjung anonim bisa membaca **semua** Account dan Contact di org demo. Untuk menutupnya: cabut permission set dari guest user, atau ubah OWD eksternal Account/Contact ke Private (setting keamanan org).
- [x] **Artikel Knowledge SOP canvassing** dibuat sebagai **Draft** (`ka0gL000002UnLVQA0`, UrlName `SOP-Practical-Guide-B2B-Corporate-Canvassing-Mobile`), judul & ringkasan Bahasa Inggris (terjemahan dari backup). **Isi lengkap SOP tidak ada di backup**, jadi body belum diisi (TBD) dan **belum dipublikasikan**. Publish setelah isi lengkap tersedia.
- Data category `Knowledge_Categories` (Sales Operations > Field Sales Playbook) belum dideploy; artikel belum dikategorikan.
- Login As: aktifkan manual di Setup bila perlu.

## Fase 0 — Persiapan (manual, oleh Alek)

- [x] **0.1** Pastikan alias benar. Kalau belum login: `sf org login web --alias des26-sdo`
- [x] **0.2** Alias `des26-sdo` sudah ditambahkan ke `.claude/allowed-orgs.txt`.
- [ ] **0.3** Konfirmasi org ini org demo (SDO), bukan production klien.
- [ ] **0.4** Putuskan 2 user pemilik data (di org lama: *Team Lead Demo* = manager, *Sales User* = rep). Isi di sini:
  - Manager → username: `team.lead.demo@des26.sdo.demo` · Id: `005gL00000S2ITlQAN` (profil Standard User, role di-assign setelah role terdeploy)
  - Sales rep → username: `sales.user.demo@des26.sdo.demo` · Id: `005gL00000S2IWzQAN` (profil Standard User)
  (Bisa pakai user admin untuk keduanya kalau lisensi terbatas; forecast rollup jadi tidak terlihat.)

### Pre-check read-only (tidak mengubah org)

```bash
# Tipe org: SDO = production-type → deploy Apex WAJIB lulus test & coverage ≥75% per class
sf data query -o des26-sdo -q "SELECT OrganizationType, IsSandbox, DefaultCurrencyIsoCode FROM Organization"
# Quote aktif? (wajib untuk Quote, QuoteLineItem, approval & VF)
sf sobject describe -o des26-sdo -s Quote --json | head -5
# Apa yang sudah ada (hindari tertimpa)
sf data query -o des26-sdo -q "SELECT DeveloperName FROM CustomApplication WHERE DeveloperName='Taman_Safari'"
sf data query -o des26-sdo -t -q "SELECT DeveloperName FROM FlexiPage WHERE DeveloperName IN ('SDO_Account_Default','Contact_Record_Page','Lead_Taman_Safari','Opportunity_Taman_Safari','Event_Record_Page')"
sf data query -o des26-sdo -t -q "SELECT QualifiedApiName FROM EntityDefinition WHERE QualifiedApiName IN ('Taman_Payment__c','Affiliate_Code__c','Commission_Statement__c','Redemption__c')"
sf data query -o des26-sdo -q "SELECT Name FROM Pricebook2"
sf data query -o des26-sdo -q "SELECT Id, Username, Name, UserRole.Name FROM User WHERE IsActive=true AND UserType='Standard' ORDER BY Name"
```

Catat hasilnya. **Berhenti** kalau `CustomApplication Taman_Safari` atau Contact_Record_Page sudah ada dan dipakai demo lain — bicarakan dulu.
`SDO_Account_Default` harus ada (app memakainya untuk Account); kalau tidak ada, ganti di `applications/Taman_Safari.app-meta.xml`.

---

## Fase 1 — Siapkan source lokal (tidak menyentuh org)

### 1.1 Gabungkan fitur check-in ke `force-app`

```bash
cd /Users/aleknurfatman/Downloads/LKS/Project/salesforce/TamanSafariNew-deploy-main
D=force-app/main/default
cp checkin-feature/classes/{CheckInService,CheckInServiceTest,Geolocation_Controller,Test_Geolocation}.cls* $D/classes/
rsync -a --ignore-existing checkin-feature/lwc/ $D/lwc/           # geoCheckinPanel sudah ada & identik
mkdir -p $D/objects/Activity/fields $D/remoteSiteSettings
cp checkin-feature/objects/Activity/fields/*.xml $D/objects/Activity/fields/
cp checkin-feature/objects/Lead/fields/*.xml     $D/objects/Lead/fields/
cp checkin-feature/objects/Account/fields/*.xml  $D/objects/Account/fields/
cp checkin-feature/remoteSiteSettings/Geoapify.remoteSite-meta.xml $D/remoteSiteSettings/
```

- `geoapifyController` **ikut disalin** (koreksi): dipanggil `CheckInService` (`GeoapifyReverse`), tanpa class ini kompilasi gagal. Coverage-nya perlu dicek saat test dijalankan.
- [x] **Label** (sudah dikerjakan 10 Des): 2 entri `<labels>` (`GeoLocation_API_Key`, `Geolocation_URL`) dari `checkin-feature/labels/CustomLabels.labels-meta.xml`
  ke dalam `$D/labels/CustomLabels.labels-meta.xml` (tambahkan, jangan timpa file).
  ⚠️ `GeoLocation_API_Key` berisi API key Geoapify asli — cek apakah key itu boleh dipakai di org ini; jangan ditempel ke chat/dokumen.

### 1.2 Ambil field yang hilang dari backup

`Opportunity.Preferred_Park_Location__c` dirujuk VR `Product_Must_Match_Park_Location`, data, dan seed script, tetapi **tidak ada di `force-app`**.
Field itu dan 2 role ada di backup (format MDAPI):

```bash
TMP=/private/tmp/claude-501/s/117389724763/scratchpad/ts-mdapi
sf project convert mdapi -r backup/TamanSafari-BACKUP-20261022/metadata/unpackaged -d $TMP
cp $TMP/main/default/objects/Opportunity/fields/Preferred_Park_Location__c.field-meta.xml $D/objects/Opportunity/fields/
mkdir -p $D/roles && cp $TMP/main/default/roles/Taman_Safari_Sales_{Manager,Rep}.role-meta.xml $D/roles/
```
(Kalau path hasil convert berbeda, cari dengan `find $TMP -name 'Preferred_Park_Location__c*'`.)

### 1.3 Ganti user dari org lama

`demo.me@sdo.com` tidak ada di org baru. Ganti dengan username admin org tujuan di:
- [ ] `approvalProcesses/Quote.Quote_Discount_Approval.approvalProcess-meta.xml` (approver, baris ±18)
- [ ] `dashboards/Taman_Safari_Dashboards/Hall_of_Fame_Sales_Dashboard.dashboard-meta.xml` (`<owner>` dan `<runningUser>`)

### 1.4 Buat manifest per fase

Prinsip: **object standar dideploy per `CustomField`, bukan `CustomObject`.** File `Account.object-meta.xml`/`Opportunity.object-meta.xml`
membawa `sharingModel` (OWD) dari org lama — deploy sebagai CustomObject akan mengubah sharing org (setting keamanan, dilarang).
Field ber-prefix `SDO_`, managed (`pi__`, `et4ae5__`, `maps__`, `EDY_ORGCUSTOM__`) dan field standar tidak ikut.

Simpan script ini ke `scripts/gen_manifest_des.py`, jalankan `python3 scripts/gen_manifest_des.py`:

```python
import os
D = 'force-app/main/default'
OUT = 'manifest/des-sdo'
os.makedirs(OUT, exist_ok=True)
SKIP_PREFIX = ('SDO_', 'Sdo_', 'pi__', 'et4ae5__', 'maps__', 'EDY_ORGCUSTOM__', 'Maps_')

def fields(obj):
    p = f'{D}/objects/{obj}/fields'
    if not os.path.isdir(p): return []
    return [f'{obj}.{f[:-15]}' for f in sorted(os.listdir(p))
            if f.endswith('__c.field-meta.xml') and not f.startswith(SKIP_PREFIX)]

def pkg(name, types):
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<Package xmlns="http://soap.sforce.com/2006/04/metadata">\n'
    for t, ms in types.items():
        x += '    <types>\n' + ''.join(f'        <members>{m}</members>\n' for m in ms) + f'        <name>{t}</name>\n    </types>\n'
    open(f'{OUT}/{name}', 'w').write(x + '    <version>67.0</version>\n</Package>\n')

STD = ['Account', 'Contact', 'Lead', 'Opportunity', 'Product2', 'Quote', 'QuoteLineItem', 'Activity']
pkg('1-skema.xml', {
    'CustomObject': ['Taman_Payment__c', 'Affiliate_Code__c', 'Commission_Statement__c', 'Redemption__c'],
    'CustomField': sum((fields(o) for o in STD), []),
    'RecordType': ['Account.Account_Taman_Safari', 'Account.Account_Pertner_TS', 'Contact.Contact_Taman_Safari',
                   'Lead.Lead_Taman_Safari', 'Opportunity.Taman_Safari', 'Event.Geolocation'],
    'BusinessProcess': ['Opportunity.Taman Safari'],
    'ValidationRule': ['Opportunity.Payment_Required_Before_Closed_Won', 'Opportunity.Payment_Terms_Locked_After_Proposal',
                       'Opportunity.Payment_Terms_Rules', 'Opportunity.Wajib_Loss_Reason_Sebelum_Closed_Lost',
                       'Opportunity.Wajib_PO_Sebelum_Closed_Won', 'Opportunity.Wajib_produk_sebelum_quotation',
                       'OpportunityLineItem.Product_Must_Match_Park_Location'],
    'CustomTab': ['Affiliate_Code__c', 'Commission_Statement__c', 'Redemption__c'],
    'Role': ['Taman_Safari_Sales_Manager', 'Taman_Safari_Sales_Rep'],
})
pkg('2-kode.xml', {
    'ApexClass': ['OpportunityPaymentScheduler', 'OpportunityPaymentSchedulerTest',
                  'AffiliateCommissionSummaryController', 'AffiliateCommissionSummaryControllerTest',
                  'GuestRedeemVoucherController', 'GuestRedeemVoucherControllerTest',
                  'QuoteTemplatePDFController', 'QuoteTemplatePDFControllerTest',
                  'CheckInService', 'CheckInServiceTest', 'Geolocation_Controller', 'Test_Geolocation'],
    'ApexTrigger': ['OpportunityPaymentTrigger'],
    'ApexPage': ['GuestRedeemVoucher', 'QuoteTemplatePDF', 'QuoteTemplatePDFPreview'],
    'LightningComponentBundle': ['affiliateCommissionSummary', 'guestRedeemVoucher', 'geoCheckinPanel', 'geoCheckoutPanel',
                                 'geoCheckinHistory', 'salesforceCheckinMaps', 'salesforceCheckoutMaps', 'checkOutLocation',
                                 'photoCaptureModal', 'signaturePadModal'],
    'Flow': ['Redeem_Affiliate_Voucher', 'Request_New_Affiliate_Code'],
    'CustomLabel': ['GeoLocation_API_Key', 'Geolocation_URL'],
    'RemoteSiteSetting': ['Geoapify'],
})
pkg('3-app.xml', {
    'Layout': ['Account-Account Layout - Partner Taman Safari', 'Account-Account Layout - Taman Safari',
               'Contact-SDO - Contact - Taman Safari', 'Lead-Lead Layout - Taman Safari',
               'Opportunity-Opportunity Layout - Taman Safari', 'Affiliate_Code__c-Affiliate Code Layout',
               'Commission_Statement__c-Commission Statement Layout', 'Redemption__c-Redemption Layout',
               'Product2-Product Layout', 'Quote-Quote Layout', 'QuoteLineItem-Quote Line Item Layout', 'Event-Event Layout'],
    'FlexiPage': ['Lead_Taman_Safari', 'Opportunity_Taman_Safari', 'Contact_Record_Page', 'Event_Record_Page',
                  'Taman_Safari_UtilityBar'],
    'CustomApplication': ['Taman_Safari'],
    'ContentAsset': ['images_2'],
    'StaticResource': ['TamanSafariLogoDark'],
    'Document': ['SDO_Images_Logos_Buttons', 'SDO_Images_Logos_Buttons/TamanSafariLogo', 'SDO_Images_Logos_Buttons/CompanyLogo'],
    'Letterhead': ['TamanSafari_Corporate'],
    'Workflow': ['Quote'],
    'ApprovalProcess': ['Quote.Quote_Discount_Approval'],
    'Report': ['Taman_Safari_Reports', 'Taman_Safari_Reports/Hall_of_Fame_Sales'],
    'Dashboard': ['Taman_Safari_Dashboards', 'Taman_Safari_Dashboards/Hall_of_Fame_Sales_Dashboard'],
    'PermissionSet': ['Taman_Safari_Admin_Access', 'Opportunity_Payment_Access', 'Geo_Check_In_Access',
                      'Taman_Safari_Field_Access', 'Taman_Safari_Affiliate_Portal_View',
                      'Taman_Safari_Guest_Redeem_Access', 'Forecast_Access'],
})
print('manifest dibuat di', OUT)
```

Catatan isi manifest:
- `Contact_Record_Page` dan layout `Product2-Product Layout`, `Quote-Quote Layout`, `Event-Event Layout` bisa **menimpa** versi SDO yang sudah ada. Kalau pre-check menunjukkan sudah ada dan dipakai demo lain, keluarkan dari manifest.
- Workflow `Quote` hanya berisi 3 field update untuk approval process (status In Review / Approved / Rejected).

---

## Fase 2 — Deploy skema (`1-skema.xml`)

```bash
sf project deploy start -x manifest/des-sdo/1-skema.xml -o des26-sdo --dry-run -w 30
# kalau dry-run bersih:
sf project deploy start -x manifest/des-sdo/1-skema.xml -o des26-sdo -w 30
```

Kemungkinan error dan tindakannya:
- *Picklist value tidak ada di Opportunity Stage* (business process `Taman Safari` pakai stage Qualification, Discovery, Proposal/Quote, Negotiation, Closed Won/Lost):
  tambahkan stage yang kurang lewat Setup → Opportunity → Stage. Jangan deploy `standardValueSets/OpportunityStage` utuh — itu mengganti seluruh daftar stage org.
- *Field X does not exist* di record type: field itu ber-prefix SDO dan tidak ada di SDO versi ini → hapus `<picklistValues>` field tsb dari file record type.
- Error pada field di `objects/Account|Contact|Lead|Product2/fields`: keluarkan field yang bermasalah dari manifest bila bukan field Taman Safari.

- [x] Skema berhasil dideploy — deploy ID `0AfgL00000hKgFFSA0`, 240/240 komponen, 0 error (10 Des 2026)

---

## Fase 3 — Deploy kode (`2-kode.xml`) — Apex, LWC, VF, Flow

**Status validasi (10 Des 2026):** check-only `0AfgL00000hKgrxSAC` → **Succeeded, 33/33 komponen, 0 error kompilasi**. Perbaikan yang dilakukan sebelum lolos: `geoapifyController` ditambahkan, label `GeoLocation_API_Key` & `Geolocation_URL` digabung ke `force-app`, `StaticResource TamanSafariLogoDark` dipindah dari `3-app.xml` ke `2-kode.xml`.
**Deploy sungguhan (10 Des 2026):** `0AfgL00000hK5FiSAK` → **Succeeded, 33/33 komponen**. Test run `707gL00001jWjdW`: **37 dijalankan, 19 gagal (pass rate 49%)**.
Penyebab semua kegagalan: `System.DmlException: fields being inaccessible` (FLS). Permission set (`Taman_Safari_Admin_Access`, `Taman_Safari_Field_Access`, `Opportunity_Payment_Access`) ada di `3-app.xml`, belum dideploy, jadi belum bisa di-assign. Coverage: `CheckInService` 82%, `Geolocation_Controller` 76%, `QuoteTemplatePDFController` 91%, `geoapifyController` 54%, `OpportunityPaymentScheduler` 19%.
**Catatan lama (sebelum deploy):** laporan validasi mencatat **0 test dijalankan** (meski `RunSpecifiedTests` dengan 6 test class). Pass/fail test dan coverage belum diketahui. Deploy sungguhan dengan `RunSpecifiedTests` akan menjalankan test di org dan rollback otomatis bila gagal.


SDO = org bertipe production: **wajib** menjalankan test. Test class sudah ada di folder (tidak membuat test baru).

```bash
sf project deploy validate -x manifest/des-sdo/2-kode.xml -o des26-sdo -w 45 -l RunSpecifiedTests \
  -t OpportunityPaymentSchedulerTest -t AffiliateCommissionSummaryControllerTest -t GuestRedeemVoucherControllerTest \
  -t QuoteTemplatePDFControllerTest -t CheckInServiceTest -t Test_Geolocation
# validasi sukses → quick deploy pakai Job ID dari output validate:
sf project deploy quick -i <JOB_ID> -o des26-sdo -w 30
```

- Dengan `RunSpecifiedTests`, **setiap** class/trigger dalam paket harus ≥75% coverage. Kalau satu class gagal (paling rawan:
  `Geolocation_Controller`, `CheckInService`), pilihannya: (a) keluarkan modul check-in dari fase ini dan hapus `geoCheckinPanel`
  dari `Lead_Taman_Safari` + `geoCheckoutPanel` dari `Event_Record_Page`, atau (b) deploy tanpa modul check-in dulu. Putuskan bersama, jangan menulis test baru tanpa persetujuan.
- Test hasil di org lama: 36/36 lulus (22 Okt 2026), coverage 91–98% untuk class utama.

- [ ] Kode berhasil dideploy

---

## Fase 4 — Deploy UI, app, permission set (`3-app.xml`)

```bash
sf project deploy start -x manifest/des-sdo/3-app.xml -o des26-sdo --dry-run -w 30
sf project deploy start -x manifest/des-sdo/3-app.xml -o des26-sdo -w 30
```

Lalu:
- [ ] Assign permission set ke admin & kedua user demo (**sebelum load data** — field baru tidak punya FLS di profil mana pun;
  tanpa ini script restore diam-diam membuang field yang tidak terlihat):
  ```bash
  # satu perintah per permission set; cek `sf org assign permset --help` untuk bentuk flag user (-b / --on-behalf-of)
  for PS in Taman_Safari_Admin_Access Opportunity_Payment_Access Geo_Check_In_Access Taman_Safari_Field_Access Forecast_Access; do
    sf org assign permset -o des26-sdo -n $PS
  done
  for U in team.lead.demo@des26.sdo.demo sales.user.demo@des26.sdo.demo; do
    for PS in Taman_Safari_Admin_Access Opportunity_Payment_Access Geo_Check_In_Access Taman_Safari_Field_Access; do
      sf org assign permset -o des26-sdo -n $PS -b $U
    done
  done
  ```
- [ ] Setup (manual): **Page Layout Assignment** untuk profil System Administrator → record type Taman Safari pakai layout "… - Taman Safari".
  Record type default profil tidak perlu diubah.
- [ ] Setup (manual): **App Manager → Taman Safari → User Profiles**, tambahkan System Administrator (dan profil user demo).
- [ ] Set role kedua user: manager → `Taman Safari Sales Manager`, rep → `Taman Safari Sales Rep`.
- [ ] Buka app Taman Safari, cek logo, tab, utility bar, dan Lightning page Lead/Opportunity tampil.

---

## Fase 5 — Load data demo

Jangan pakai `data-migrasi/*.json`: file itu berisi RecordTypeId, Pricebook2Id, PricebookEntryId dan WhatId dari org lain (hardcoded) dan akan gagal.
Pakai backup bersih + script restore `scripts/data/tamansafari/restore/` yang sudah memetakan Id lama → baru (`idmap.json`).

### 5.1 Sesuaikan script (lokal)

- [ ] `restore_lib.py`:
  - `ORG = 'des26-sdo'`
  - `D = '<root proyek>/backup/TamanSafari-BACKUP-20261022/data/'`
  - `PROJ = '<root proyek>'` (path lama `/Users/macbooklks1/...` tidak ada di mesin ini)
- [ ] `phase1.py`: setelah load Account, set `RecordTypeId` ke `Account_Taman_Safari` (backup tidak menyimpan RT Account). Query Id RT seperti di `phase3.py`.
- [ ] `phase3.py`: isi `OWN = {'005Bh000006MpN0IAK': '<Id manager>', '005Bh000006LFYbIAO': '<Id rep>'}` dari Fase 0.4.
- [ ] `phase7.py`: ganti `B` menjadi `'<root proyek>/data/'` (isi sama: 6 partner Account, 13 Affiliate Code, 7 Commission Statement, 13 Redemption).
- [ ] Hapus `idmap.json` / `final_opps.json` lama kalau ada (mulai bersih).

### 5.2 Jalankan berurutan (dari folder `scripts/data/tamansafari/restore`)

| Urutan | Script | Isi | Catatan |
|---|---|---|---|
| 1 | `phase1.py` | Account, Contact, Lead, Product2 (15) | lewati "Sample Account for Entitlements" |
| 2 | `phase2.py` | Pricebook "B2B Custom Pricebook" + 2×PricebookEntry | |
| 3 | `phase3.py` | 25 Opportunity (stage awal Qualification, tanpa termin) + 45 OLI | stage ditahan karena VR "wajib produk sebelum quotation" |
| 4 | `phase4.py` | isi `Payment_Terms__c` → trigger membuat Taman_Payment__c | target 57 record |
| 5 | `phase5.py` | sesuaikan nominal/status Taman_Payment__c, lalu stage akhir & Closed Won + PO | VR "Payment required before Closed Won" |
| 6 | `phase6.py` | 29 Event, 23 Task, 6 ForecastingQuota | Quota butuh Forecast aktif (Fase 6); kalau belum, komentari bagian quota |
| 7 | `phase7.py` | partner Account + data afiliasi | |

Field BANT di Event (`Authority__c`, `Budget__c`, `Need__c`, `Timeline__c`) tidak ada di metadata folder ini → otomatis dibuang oleh script (wajar).

### 5.3 Verifikasi jumlah

```bash
sf data query -o des26-sdo -q "SELECT StageName, COUNT(Id) n, SUM(Amount) total FROM Opportunity WHERE RecordType.DeveloperName='Taman_Safari' GROUP BY StageName"
sf data query -o des26-sdo -q "SELECT COUNT(Id) FROM Taman_Payment__c"
sf data query -o des26-sdo -q "SELECT COUNT(Id) FROM Redemption__c"
```
Target: 25 Opportunity (Qualification 2, Discovery 5, Proposal/Quote 8, Negotiation 7, Closed Won 3), total Rp 3.129.500.000, 57 Taman_Payment__c, 13 Redemption__c.

- [ ] Data lengkap

---

## Fase 6 — Opsional

- [ ] **Collaborative Forecast**: aktifkan di Setup → Forecasts Settings (tipe *Opportunity Revenue*), set Forecast Manager di role manager,
  lalu jalankan `scripts/data/tamansafari/seed_tamansafari_demo.apex` (quota Q4 2026: rep Rp 500 jt/bln, manager Rp 1 M/bln).
  Script itu mencari user dengan username mengandung `teamlead`/`testsales` — sesuaikan query user-nya dulu.
- [ ] **Portal partner** (`manifest/package-fase2b.xml`: ExperienceBundle `Taman_Safari1`, Network, CustomSite, NavigationMenu): butuh lisensi
  Partner Community dan Experience Cloud aktif; network menyebut profil `partner community user`, `gold partner user`. Deploy terpisah setelah semua di atas stabil.
- [ ] **Knowledge**: 1 artikel SOP canvassing di `backup/.../Knowledge__kav.clean.json`, buat manual kalau Knowledge aktif.
- [ ] **Login As**: kalau perlu impersonasi user, aktifkan manual di Setup (setting keamanan — tidak dideploy).

---

## Sengaja TIDAK ikut dideploy

| Komponen | Alasan |
|---|---|
| `Visit_Form__c`, `Field_Sales_Config__mdt` + record, notification type `Field_Visit_*`, custom permission `Bypass_Visit_Lock`/`Review_Visit_Investigation`, label `FV_*`/`Visit_*` | Sisa modul Field Visit hasil rekonstruksi (`gen_visit.py`); Apex/LWC-nya tidak ada di folder → tidak berfungsi |
| Named/External Credential `N8N_*` | Integrasi n8n scoring modul Field Visit; butuh endpoint & secret |
| `geoapifyController`, folder `ci_probe/` | Tidak dipakai / tanpa test / eksperimen |
| `profiles/Admin`, `profiles/Taman Safari Profile` | Menimpa profil org; akses diganti permission set |
| `objects/*/*.object-meta.xml` object standar, list view standar | Membawa sharing model & setting SDO org lama |
| `standardValueSets/*` | Mengganti seluruh daftar picklist standar org; tambah value manual bila perlu |
| `Account_Record_Page`, `Account_Record_Page1` | Pakai komponen Manufacturing Cloud; app memakai `SDO_Account_Default` |
| `pathAssistants/SDO_*`, `Sales_Path`, `duplicateRules`, `quickActions/WorkOrder.*`, `queues/SDO_*`, `datacategorygroups` | Bawaan SDO, bukan bagian Taman Safari |
| `settings/Security` (backup) | Setting keamanan org — dilarang diubah lewat deploy |
| `data-migrasi/*.json` | Id hardcoded dari org lain |

---

## Rollback

Project ini melarang destructive changes dan `sf project delete`. Kalau perlu membatalkan: nonaktifkan app (App Manager → hide),
nonaktifkan trigger/flow/VR lewat Setup, dan hapus data dengan menghapus Opportunity/Account demo secara manual. Hapus komponen metadata hanya manual oleh Alek di Setup.

## Checklist akhir demo (dari `DEMO-SCRIPT-TamanSafari.md` & `10-demo-plan.md`)

- [ ] Pipeline 25 deal terlihat di app Taman Safari
- [ ] Tambah produk lokasi taman lain → ditolak VR
- [ ] Isi Payment Terms → Taman_Payment__c terbentuk otomatis; terkunci setelah Proposal/Quote
- [ ] Quote diskon >20% masuk approval, PDF quote ter-generate
- [ ] Geo check-in dari Lead (butuh izin lokasi browser/HP + HTTPS)
- [ ] Dashboard Hall of Fame Sales tampil
- [ ] (opsional) Forecast rollup rep → manager, portal partner

---

## Fase 7 — Modul Field Visit dari `lwcVisit` (11 Des 2026) — **lokal saja, belum dideploy**

Sumber: `/Users/aleknurfatman/Downloads/LKS/Project/salesforce/lwcVisit/` (modul Field Visit asli: `Visit_Form__c`, 26 class Apex, 4 trigger, 17 LWC, tab **Field Visit**, report & dashboard audit, AI scoring via n8n).

### Yang sudah digabung ke `force-app`
- 162 file baru disalin apa adanya.
- Versi `lwcVisit` **menggantikan** versi rekonstruksi di project ini (belum pernah dideploy): `Visit_Form__c` + 75 field, `Field_Sales_Config__mdt` + record Default, field `ContentVersion`, custom permission, notification type, named/external credential n8n.
- `geoapifyController`: versi `lwcVisit` (menambah method `getAddress`, sisanya sama).
- `photoCaptureModal`, `signaturePadModal`: versi `lwcVisit` (menambah properti opsional; tetap kompatibel dengan `geoCheckinPanel`).
- Label: 180 label `lwcVisit` + 2 label geolocation project ini = 182.
- App `Taman_Safari`: ditambah tab `Field_Visit`; override halaman yang ada tetap.
- Dashboard `Field_Visit_Audit_Dashboard`: owner/running user diganti ke `alek.desember2026@sdo.demo`.
- **Tetap versi project ini:** FlexiPage Lead/Event/Account (masih memakai `geoCheckinPanel`/`geoCheckoutPanel`), report & dashboard Hall of Fame, folder dashboard, `Opportunity.Preferred_Park_Location__c` (nilai picklist sama).
- Ikut tersalin tapi **tidak** masuk manifest: FlexiPage bawaan SDO (`*_UtilityBar` aplikasi lain, `Home_Page_Default`, `Account_Record_Page2`), named/external credential n8n, permission set `Field_Visit_AI_Integration`.
- Manifest: `manifest/des-sdo/4-visit.xml` (87 komponen, dibuat oleh `scripts/gen_manifest_des.py`).

### Keputusan sebelum deploy
1. **Tanpa test class.** 26 class Apex di modul ini tidak punya test. Deploy `2-kode.xml` sebelumnya lolos walau laporan mencatat 0 test, jadi org trial ini kemungkinan tidak menegakkan coverage 75%, tetapi itu **harus dibuktikan** dengan validate dulu. Sesuai aturan demo, test tidak ditulis tanpa persetujuan.
2. **Integrasi n8n (AI scoring).** `Field_Visit_Rep` dan `Field_Visit_Admin` merujuk credential n8n (`https://n8n.langitkreasi.com`). Pilihan: ikut deploy credential (secret diisi Alek sendiri di Setup), atau hapus rujukan itu dari kedua permission set dan matikan AI scoring. Integrasi pihak ketiga di luar lingkup deck V2.
3. **Trigger baru pada Account & Lead** (`AccountTrigger`, `LeadTrigger`, after insert/update) menjalankan geocoding alamat lewat Geoapify (queueable/callout) setiap kali Account/Lead disimpan, termasuk saat import data.
4. **Halaman Lead/Account:** tetap `geoCheckinPanel` (fitur check-in lama, sudah dipakai di skrip video), atau ganti ke `fieldVisitExperience` seperti di `lwcVisit`. Saat ini keduanya tersedia: check-in lama di halaman Lead, modul baru lewat tab **Field Visit**.
5. Data demo kunjungan: script di `lwcVisit/scripts/` (`create-demo-green/yellow-red/visits.apex`, `setup-accounts-contacts.apex`) belum disalin dan belum dijalankan.

### Langkah deploy (setelah keputusan di atas)
```bash
sf project deploy validate -x manifest/des-sdo/4-visit.xml -o des26-sdo -w 30 -l RunLocalTests
# kalau lolos:
sf project deploy quick -i <JOB_ID> -o des26-sdo -w 30
sf org assign permset -o des26-sdo -n Field_Visit_Admin            # admin
sf org assign permset -o des26-sdo -n Field_Visit_Manager -b team.lead.demo@des26.sdo.demo
sf org assign permset -o des26-sdo -n Field_Visit_Rep -b sales.user.demo@des26.sdo.demo
```
