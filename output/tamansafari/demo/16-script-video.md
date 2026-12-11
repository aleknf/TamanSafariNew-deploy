# Script Video Demo Taman Safari

**Video Title:** Connected Care Across Indonesia: Reimagining the IHC Patient Journey with Salesforce

**Jadwal:** Selasa mulai · Kamis first draft

Legenda status: ✅ siap · 🟡 perlu dicek/disiapkan · ❌ belum ada

## Ringkasan

| Scene | Waktu | Judul | Screen | Status |
|---|---|---|---|---|
| 1.1 | 0:00–0:30 | Opening: the problem today | Slide | ✅ |
| 1.2 | 0:30–1:00 | Opening: one flow | Slide | ✅ |
| 2.1 | 1:00–1:20 | A new corporate lead | Desktop: App Taman Safari, tab Leads | 🟡 |
| 2.2 | 1:20–1:45 | Check-in rejected | Mobile: Salesforce app, record Lead | 🟡 |
| 2.3 | 1:45–2:20 | Check-in with proof | Mobile: Salesforce app, record Lead | 🟡 |
| 2.4 | 2:20–2:40 | Check-out and meeting notes | Mobile atau Desktop: record Event | 🟡 |
| 2.5 | 2:40–3:00 | Convert: history stays with the account | Desktop: record Lead → Convert | ✅ |
| 3.1 | 3:00–3:30 | Products and built-in rules | Desktop: record Opportunity | ✅ |
| 3.2 | 3:30–4:00 | Quotation with a discount | Desktop: record Quote | 🟡 |
| 3.3 | 4:00–4:20 | One-click approval | Desktop: login approver, Items to Approve | 🟡 |
| 3.4 | 4:20–4:45 | Branded PDF to the client | Desktop: record Quote | 🟡 |
| 3.5 | 4:45–5:00 | Payment in instalments | Desktop: record Opportunity | ✅ |
| 4.1 | 5:00–6:00 | Taman Safari's own documents | Slide / mockup | ❌ |
| 4.2 | 6:00–6:25 | Partner portal: commission at a glance | Browser incognito: Partner Portal | 🟡 |
| 4.3 | 6:25–6:50 | One code per channel | Browser incognito: Partner Portal | 🟡 |
| 4.4 | 6:50–7:15 | Guest redeems a voucher | Browser: beranda portal tanpa login | ✅ |
| 4.5 | 7:15–7:30 | Partner sales become revenue | Desktop: Opportunities | ✅ |
| 5.1 | 7:30–7:55 | Live sales leaderboard | Desktop: Dashboard Hall of Fame Sales | 🟡 |
| 5.2 | 7:55–8:20 | Forecast against target | Desktop: tab Forecasts (login manajer) | 🟡 |
| 5.3 | 8:20–8:40 | Executive view in Tableau Next | Slide / mockup | ❌ |
| 5.4 | 8:40–9:00 | Closing | Slide | ✅ |

---

## 1. Opening

### 1.1 Opening: the problem today (0:00–0:30)

- **Screen:** Slide
- **Actions:** Judul video, lalu ikon masalah muncul bergantian: beberapa sistem terpisah (termasuk Mekari), dashboard terpisah per sistem, histori klien hilang saat sales resign, approval diskon di luar sistem.
- **Status:** Slide dibuat tim video. ✅
- **Notes:**
  - https://tamansafari.com/id/
  - https://worldworthy.org/lists/zoos-aquariums/ — win #1 best Zoo in Asia, #8 in the world

**Script English**

> Taman Safari Indonesia is ranked number 8 among the world's best zoos and aquariums in Worldworthy's 2026 list, the highest-ranked from Asia. A world-class park deserves a world-class way of selling.
>
> Behind that success, Taman Safari already works with digital tools, including Mekari. But the systems are separate. Data is spread across them, and each one has its own dashboard, so there is no single source of truth. When a salesperson leaves, part of the client history goes with them, and discount approvals still happen outside the system.

**Script Indo**

> Taman Safari sebenarnya sudah memakai sistem digital, termasuk Mekari. Masalahnya, sistemnya terpisah-pisah. Data tersebar di beberapa tempat dan setiap sistem punya dashboard sendiri, jadi belum ada satu sumber data yang sama. Saat seorang sales resign, sebagian histori klien ikut hilang, dan approval diskon masih terjadi di luar sistem.

### 1.2 Opening: one flow (0:30–1:00)

- **Screen:** Slide
- **Actions:** Tampilkan gambar process flow. Sorot berurutan: Customer Channels → Sales Cloud → One Source of Truth → Experiences → Analytics.
- **Status:** `15-process-flow/taman-safari-process-flow.png` ✅

**Script English**

> Salesforce brings the corporate pipeline into one place. Visits, quotations, approvals, partner sales and targets share the same data, and management reads one set of dashboards. Let's follow one corporate deal, from the first contact to the money coming in.

**Script Indo**

> Salesforce menyatukan pipeline korporat di satu tempat. Kunjungan, quotation, approval, penjualan mitra, sampai target memakai data yang sama, dan manajemen cukup membaca satu set dashboard. Mari kita ikuti satu deal korporat, dari kontak pertama sampai uang masuk.

---

## 2. Lead dan Kunjungan

### 2.1 A new corporate lead (1:00–1:20)

- **Screen:** Desktop: App Taman Safari, tab Leads
- **Actions:** App Launcher → Taman Safari → Leads. Buka lead PT Suka Maju. Sorot Path, lalu isi Preferred Location dan Estimated Pax.
- **Status:** Lead "Suka Maju, PT". 🟡 Ganti nama contact (sekarang tidak layak tampil).

**Script English**

> A new corporate lead comes in. PT Suka Maju is planning a company outing. The rep sees which stage it is in, and records the park the client prefers and the size of the group.

**Script Indo**

> Lead korporat baru masuk. PT Suka Maju sedang merencanakan outing perusahaan. Sales langsung melihat tahapannya, lalu mencatat taman yang diminati dan jumlah peserta.

### 2.2 Check-in rejected (1:20–1:45)

- **Screen:** Mobile: Salesforce app, record Lead
- **Actions:** Di HP, buka lead → panel Geo Check-In → tap Check-In saat berada di luar radius. Error dan jarak muncul.
- **Status:** 🟡 Set titik lokasi lead dulu (Set Target Here). Belum diuji di HP.

**Script English**

> Before the meeting, the rep checks in from the Salesforce mobile app. If they are not actually at the client's location, the check-in is rejected on the spot, and the distance is shown.

**Script Indo**

> Sebelum meeting, sales check-in dari aplikasi Salesforce di HP. Kalau posisinya tidak benar-benar di lokasi klien, check-in langsung ditolak dan jaraknya ditampilkan.

### 2.3 Check-in with proof (1:45–2:20)

- **Screen:** Mobile: Salesforce app, record Lead
- **Actions:** Di lokasi klien: Check-In → ambil foto → tanda tangan PIC → Confirm. Tunjukkan Event yang terbentuk.
- **Status:** 🟡 Belum diuji di HP; butuh izin lokasi.

**Script English**

> At the client's office, the check-in goes through. The rep adds a photo and the client's signature as proof of the visit. The time, GPS position and distance are recorded automatically, with no manual report.

**Script Indo**

> Di kantor klien, check-in berhasil. Sales menambahkan foto dan tanda tangan PIC sebagai bukti kunjungan. Waktu, posisi GPS, dan jarak tercatat otomatis, tanpa laporan manual.

### 2.4 Check-out and meeting notes (2:20–2:40)

- **Screen:** Mobile atau Desktop: record Event
- **Actions:** Buka Event → panel Check-Out → Check-Out → isi catatan meeting dan tindak lanjut.
- **Status:** 🟡 Panel Check-Out hanya muncul di Event record type Geolocation, di dalam app Taman Safari.

**Script English**

> When the meeting ends, the rep checks out and writes down what was discussed and the next step. The length of the visit is calculated for them.

**Script Indo**

> Setelah meeting selesai, sales check-out lalu mencatat hasil pembahasan dan langkah berikutnya. Durasi kunjungan terhitung otomatis.

### 2.5 Convert: history stays with the account (2:40–3:00)

- **Screen:** Desktop: record Lead → Convert
- **Actions:** Klik Convert → Account, Contact, Opportunity terbentuk. Buka Account, sorot Activity timeline berisi kunjungan tadi.
- **Status:** ✅

**Script English**

> The lead is qualified, so we convert it. PT Suka Maju is now an account, and every visit and note stays with the account, not with the salesperson. If the rep changes, the history stays.

**Script Indo**

> Lead sudah layak, jadi kita konversi. PT Suka Maju sekarang menjadi Account, dan semua kunjungan serta catatan menempel di Account, bukan di orangnya. Kalau sales berganti, histori tetap ada.

---

## 3. Opportunity, Quote, dan Pembayaran

### 3.1 Products and built-in rules (3:00–3:30)

- **Screen:** Desktop: record Opportunity
- **Actions:** Isi Preferred Park Location = Taman Safari Bogor. Add Products dari B2B Custom Pricebook: Paket Corporate Gathering 1 Hari + Tiket Masuk Taman Safari Bogor. Coba tambah Tiket Masuk Taman Safari Prigen → ditolak.
- **Status:** ✅ Validation rule aktif. Preferred Park harus diisi dulu agar aturan berjalan.

**Script English**

> On the opportunity, the rep adds packages from the B2B price list. If they pick a ticket for a different park than the client wants, the system stops them. The rules are built in, so the pipeline stays accurate.

**Script Indo**

> Di opportunity, sales menambahkan paket dari price list B2B. Kalau memilih tiket taman yang berbeda dari keinginan klien, sistem menolaknya. Aturan bisnis sudah tertanam, jadi pipeline tetap akurat.

### 3.2 Quotation with a discount (3:30–4:00)

- **Screen:** Desktop: record Quote
- **Actions:** New Quote dari opportunity → isi diskon 25% → Submit for Approval → status berubah In Review.
- **Status:** 🟡 Quote dibuat saat rekam (belum ada Quote di org).

**Script English**

> Now the quotation. The client asks for a 25 percent discount. Anything above 20 percent needs approval, so the quote goes to the manager automatically.

**Script Indo**

> Sekarang quotation. Klien meminta diskon 25 persen. Diskon di atas 20 persen wajib disetujui, jadi quotation otomatis diteruskan ke manajer.

### 3.3 One-click approval (4:00–4:20)

- **Screen:** Desktop: login approver, Items to Approve
- **Actions:** Login sebagai approver → buka permintaan approval → Approve. Status quote menjadi Approved, riwayat approval tampil.
- **Status:** 🟡 Approval di org: 1 langkah ke 1 approver, belum aktif di mobile, label langkah masih nama orang.

**Script English**

> The manager reviews the discount and the total, and approves it in one click. Who approved it, and when, is recorded.

**Script Indo**

> Manajer melihat diskon dan total nilainya, lalu menyetujui dengan satu klik. Siapa yang menyetujui dan kapan, semuanya tercatat.

### 3.4 Branded PDF to the client (4:20–4:45)

- **Screen:** Desktop: record Quote
- **Actions:** Klik Preview and Send Quotation → tampilkan PDF ber-logo → kirim. Tunjukkan file tersimpan dan email di Activity.
- **Status:** 🟡 Uji kirim email di org ini dulu.

**Script English**

> With one click, the approved quotation becomes a branded PDF. It is saved to the record, emailed to the client and logged in the activity history.

**Script Indo**

> Dengan satu klik, quotation yang sudah disetujui menjadi PDF ber-logo Taman Safari. PDF tersimpan di record, terkirim ke email klien, dan tercatat di riwayat aktivitas.

### 3.5 Payment in instalments (4:45–5:00)

- **Screen:** Desktop: record Opportunity
- **Actions:** Buka Telkomsel - Annual Outing Taman Safari Bogor - Oct 2026. Sorot Payment Terms = 3 dan related list Payments.
- **Status:** ✅ Rp 175 jt, 3 termin.

**Script English**

> For large deals, payment comes in instalments. Enter the number of terms and the schedule is created automatically, then locked once the proposal is out.

**Script Indo**

> Untuk deal besar, pembayaran dibagi beberapa termin. Isi jumlah termin, jadwalnya terbentuk otomatis, lalu terkunci setelah proposal dikirim.

---

## 4. Dokumen Operasional dan Mitra

### 4.1 Taman Safari's own documents (5:00–6:00)

- **Screen:** Slide / mockup
- **Actions:** Tampilkan alur Confirmation Letter → Group Event Order → Banquet Event Order.
- **Status:** ❌ Belum ada di org. Putuskan dengan Lia: ambil dari org lama, slide, atau dihapus.

**Script English**

> Once a deal is won, Taman Safari's own documents follow: the Confirmation Letter, the Group Event Order and the Banquet Event Order. They are built from the same deal data, so operations receive exactly what sales agreed with the client.

**Script Indo**

> Begitu deal menang, dokumen khas Taman Safari menyusul: Confirmation Letter, Group Event Order, dan Banquet Event Order. Semuanya disusun dari data deal yang sama, sehingga tim operasional menerima persis apa yang disepakati sales dengan klien.

### 4.2 Partner portal: commission at a glance (6:00–6:25)

- **Screen:** Browser incognito: Partner Portal
- **Actions:** Login sebagai mitra Rina Travel Bali → halaman ringkasan komisi (Paid vs Accrued).
- **Status:** 🟡 Nominal komisi demo tidak wajar; skalakan atau jangan disorot.

**Script English**

> Now the partner side. Rina Travel Bali sells Taman Safari tickets through its own channels. In its portal, it sees its commission at a glance: what has been paid and what is still running.

**Script Indo**

> Sekarang sisi mitra. Rina Travel Bali menjual tiket Taman Safari lewat kanalnya sendiri. Di portalnya, mitra langsung melihat posisi komisi: yang sudah dibayar dan yang masih berjalan.

### 4.3 One code per channel (6:25–6:50)

- **Screen:** Browser incognito: Partner Portal
- **Actions:** Sorot kode RINABALI01 (Offline Store) dan RINABALI02 (Campaign). Jalankan flow Request New Affiliate Code → kode baru muncul.
- **Status:** 🟡 Flow belum diuji di portal ini.

**Script English**

> Each sales channel has its own code, so both sides can see which channel really sells. Need a code for a new campaign? The partner creates it here, without waiting for an admin.

**Script Indo**

> Setiap kanal penjualan punya kode sendiri, jadi kedua pihak bisa melihat kanal mana yang benar-benar menjual. Butuh kode untuk kampanye baru? Mitra membuatnya sendiri di sini, tanpa menunggu admin.

### 4.4 Guest redeems a voucher (6:50–7:15)

- **Screen:** Browser: beranda portal tanpa login
- **Actions:** Masukkan DENPASAROLD → ditolak. Masukkan RINABALI01 → Cek Kode → isi nama, nomor booking, kategori, qty, total → Redeem Sekarang → sukses.
- **Status:** ✅ Diuji 10 Des. Hapus data uji setelah rekam.

**Script English**

> A guest arrives with a voucher code and redeems it without creating an account. An expired code is rejected straight away. A valid one goes through in seconds.

**Script Indo**

> Tamu datang membawa kode voucher dan menukarkannya tanpa perlu membuat akun. Kode kedaluwarsa langsung ditolak. Kode yang valid selesai dalam hitungan detik.

### 4.5 Partner sales become revenue (7:15–7:30)

- **Screen:** Desktop: Opportunities
- **Actions:** Buka Opportunity `Redeem - RINABALI01 - <tanggal>` (Closed Won), lalu Redemption-nya (Accrued, komisi 10%).
- **Status:** ✅

**Script English**

> Back in Salesforce, that redemption is already a won deal in the pipeline, and the partner's 10 percent commission is calculated. Partner sales turn into Taman Safari revenue automatically.

**Script Indo**

> Kembali ke Salesforce, redeem tadi sudah menjadi deal Closed Won di pipeline, dan komisi mitra 10 persen sudah terhitung. Penjualan mitra otomatis menjadi revenue Taman Safari.

---

## 5. Analytics dan Penutup

### 5.1 Live sales leaderboard (7:30–7:55)

- **Screen:** Desktop: Dashboard Hall of Fame Sales
- **Actions:** Buka dashboard. Sorot bar leaderboard, gauge Total Revenue Closed Won, dan tabel deal per sales.
- **Status:** 🟡 Tampilan belum dicek di browser.

**Script English**

> For management, the sales leaderboard updates live: who is closing, how much revenue has been won, and which deals made it happen. One dashboard, instead of separate reports from each system.

**Script Indo**

> Bagi manajemen, leaderboard sales diperbarui secara langsung: siapa yang closing, berapa revenue yang sudah dimenangkan, dan deal mana yang menyumbangnya. Satu dashboard, bukan laporan terpisah dari tiap sistem.

### 5.2 Forecast against target (7:55–8:20)

- **Screen:** Desktop: tab Forecasts (login manajer)
- **Actions:** Buka Forecasts, pilih bulan. Sorot Commit, Best Case, Pipeline terhadap quota rep dan manajer.
- **Status:** 🟡 Quota sudah diset; rollup belum dicek di browser.

**Script English**

> In Forecasts, each rep's numbers roll up to the manager. Management sees what is committed, what is likely, and what is still in the pipeline, against a target of 500 million rupiah per rep each month.

**Script Indo**

> Di Forecasts, angka setiap sales terakumulasi ke manajer. Manajemen melihat mana yang sudah pasti, mana yang berpeluang, dan mana yang masih di pipeline, dibandingkan target 500 juta rupiah per sales setiap bulan.

### 5.3 Executive view in Tableau Next (8:20–8:40)

- **Screen:** Slide / mockup
- **Actions:** Tampilkan dashboard eksekutif Tableau Next.
- **Status:** ❌ Belum ada di org; butuh aset dari tim Tableau atau slide.

**Script English**

> For the owner, Tableau Next brings it together in one executive view: pipeline, revenue and partner performance.

**Script Indo**

> Bagi owner, Tableau Next menyatukan semuanya dalam satu tampilan eksekutif: pipeline, revenue, dan performa mitra.

### 5.4 Closing (8:40–9:00)

- **Screen:** Slide
- **Actions:** Tampilkan 4 objective, masing-masing diberi centang saat disebut.
- **Status:** Slide dibuat tim video. ✅

**Script English**

> One source of truth for the corporate pipeline. One-click approvals that stay compliant. An affiliate program measured down to the commission. And a system that keeps the history when people change. This is Taman Safari on Salesforce.

**Script Indo**

> Satu sumber data untuk pipeline korporat. Approval satu klik yang tetap patuh aturan. Program afiliasi yang terukur sampai komisinya. Dan sistem yang menjaga histori walau orangnya berganti. Inilah Taman Safari di Salesforce.
