# Alur Bisnis Video End-to-End — Taman Safari Indonesia

Dokumen kerja internal untuk sesi Alek & Lia, lalu diteruskan ke Sandi (SI Director).
Disusun 10 Des 2026 dari: catatan meeting internal 9 Des 2026, deck *Salesforce Solution Proposal V2* (4 objective), skrip demo lama (`DEMO-SCRIPT-TamanSafari.md`), dan kondisi nyata org demo `des26-sdo` per 10 Des 2026.

- **Penonton:** owner (Pak Hans), bukan tim teknis. Video sebelumnya (23 menit) terlalu teknis.
- **Durasi target:** ±9 menit, gaya *business journey* (mengacu video contoh IHC, skenario Sales & Mobile).
- **Benang merah:** satu deal korporat diikuti dari lead sampai uang masuk, lalu jalur afiliasi yang ikut menambah revenue, ditutup dengan pandangan eksekutif.
- **Bahasa narasi video:** TBD (Indonesia atau Inggris). Isi org demo berbahasa Inggris.

Status di kolom **Org** artinya: ✅ siap direkam · 🟡 ada di org tapi perlu disiapkan · ❌ belum ada di org.

---

## Ringkasan 5 babak

| # | Babak | Durasi | Objective deck yang dijawab | Org |
|---|---|---|---|---|
| 1 | Opening & masalah hari ini | 1:15 | Semua | ✅ (tanpa layar org) |
| 2 | Lead → kunjungan lapangan → Account | 2:00 | #1 one source of truth, #4 histori menempel di Account | 🟡 |
| 3 | Opportunity → Quotation → Approval | 2:00 | #2 approval 1-klik yang compliant | 🟡 |
| 4 | Proses khas Taman Safari & Afiliasi | 2:15 | #3 program afiliasi terukur sampai komisi | 🟡 afiliasi / ❌ CL-GEO-BEO |
| 5 | Visibilitas eksekutif & penutup | 1:30 | #1, #4 live leaderboard | 🟡 dashboard / ❌ Tableau Next |

---

## Babak 1 — Opening & masalah hari ini (1:15)

**Pembuka (0:15):** Taman Safari Indonesia peringkat **8 dunia** dalam daftar Worldworthy *"The World's Best Zoos & Aquariums 2026"* (skor 97,2), entri Asia tertinggi di daftar itu. Frasa "#1 Best Zoo in Asia" **tidak tertulis** di sumber (dicek 10 Des 2026); pakai "peringkat tertinggi dari Asia".

**Pesan inti:** Taman Safari sudah memakai sistem digital (termasuk Mekari), tetapi sistemnya terpecah: belum ada satu sumber data (*single source of truth*) dan dashboard terpisah per sistem. Saat sales resign, sebagian histori klien ikut hilang, dan approval diskon masih di luar sistem.

**Batasan narasi:** integrasi pihak ketiga, termasuk Mekari, **di luar lingkup** deck V2. Jangan menjanjikan integrasi; data lama masuk lewat impor template.

**Layar:** slide/animasi, bukan org. Bisa dipakai gambar arsitektur dari *technical proposal* (minta ke Naufal) `[?]`.

**Transisi:** "Mari ikuti satu deal korporat dari awal sampai uang masuk."

---

## Babak 2 — Lead → kunjungan lapangan → Account (2:00)

**Pesan inti:** sales lapangan bekerja dari HP; setiap kunjungan terverifikasi lokasinya; begitu lead jadi klien, seluruh histori menempel di Account, bukan di orang.

| Langkah | Layar | Status |
|---|---|---|
| 2.1 | Lead korporat baru masuk (list Lead, record type Taman Safari, Path) | 🟡 nama lead demo perlu diganti (lihat Persiapan) |
| 2.2 | Di HP (Salesforce Mobile App): buka Lead → panel **Geo Check-In** → check-in di luar radius ditolak | 🟡 LWC terdeploy, **belum diuji di perangkat** |
| 2.3 | Check-in di dalam radius → foto + tanda tangan → Event tercatat otomatis (koordinat, jarak, akurasi) | 🟡 sama seperti 2.2 |
| 2.4 | Check-out + catatan hasil kunjungan | 🟡 panel Check-Out hanya muncul di Event record type Geolocation dalam app Taman Safari |
| 2.5 | Convert lead → Account + Contact + Opportunity; tunjukkan activity kunjungan ikut pindah ke Account | ✅ |

**Catatan:** meeting 9 Des menyebut *Discover → Pre-visit → Visit* lewat **Mobile Action**. Yang ada di org adalah panel check-in/check-out (LWC), bukan tiga *mobile action* terpisah. Putuskan apakah cukup memakai panel ini.

---

## Babak 3 — Opportunity → Quotation → Approval (2:00)

**Pesan inti:** quotation dibuat dari sistem, diskon besar otomatis minta persetujuan, atasan menyetujui dengan satu klik, PDF ber-branding langsung terkirim ke klien.

| Langkah | Layar | Status |
|---|---|---|
| 3.1 | Opportunity hasil convert: tambah produk dari pricebook B2B | ✅ |
| 3.2 | *Guardrail* singkat (10 detik): produk taman lain ditolak (VR park), atau Closed Won tanpa PO ditolak | ✅ VR aktif |
| 3.3 | Buat Quotation dengan diskon > 20% → Submit for Approval → status **In Review** | 🟡 belum ada Quote di org; dibuat saat rekam |
| 3.4 | Approver menyetujui (idealnya dari HP) → status **Approved** | 🟡 approval aktif, **akses mobile mati** (`enableMobileDeviceAccess=false`) |
| 3.5 | **Preview and Send Quotation** → PDF tersimpan, terkirim, tercatat di timeline | 🟡 perlu uji kirim email di org ini |
| 3.6 | (20 detik) Deal besar: termin pembayaran otomatis — contoh `Telkomsel - Annual Outing Taman Safari Bogor - Oct 2026` (Rp 175 jt, 3 termin) | ✅ 57 termin ada di data |

**Gap dibanding deck:** deck menjanjikan *routing approval berdasarkan diskon **dan nilai deal***. Di org, approval hanya **satu langkah ke satu approver**, dengan kriteria `Discount = 0 OR Discount > 20` (quote tanpa diskon juga ikut approval). Label langkahnya masih memakai nama orang ("Ahmad Naufal Firdaus"), dan nama itu tampil di riwayat approval. Putuskan: narasi disesuaikan, atau approval diperbaiki sebelum rekam.

---

## Babak 4 — Proses khas Taman Safari & Afiliasi (2:30)

### 4a. CL / GEO / BEO (±0:45) — ❌ belum ada di org

Deck V2 memasukkan **Confirmation Letter (CL)**, **Group Event Order (GEO)**, dan **Banquet Event Order (BEO)** sebagai proses unik. Object, dokumen, maupun template untuk ketiganya **tidak ada** di org `des26-sdo` dan tidak ada di folder project ini. Pilihan:
1. Ambil dari org demo lama lewat metadata yang disimpan Naufal `[?]`.
2. Tampilkan sebagai slide/mockup alur, tidak di sistem.
3. Keluarkan dari video, lalu alihkan durasinya ke afiliasi.

### 4b. Afiliasi sampai komisi (±1:30)

**Pesan inti:** mitra afiliasi punya portal sendiri; tamu bisa redeem kode tanpa akun; setiap redeem otomatis jadi revenue di pipeline Taman Safari dan komisi mitra terhitung sendiri.

| Langkah | Layar | Status |
|---|---|---|
| 4.1 | Portal mitra (login `test.mitra.rina@des26.sdo.demo`, Rina Travel Bali): ringkasan komisi Paid vs Accrued | 🟡 **nominal komisi tidak wajar** (lihat Persiapan) |
| 4.2 | Kode afiliasi per kanal (Offline Store, Campaign) + minta kode baru (flow **Request New Affiliate Code**) | 🟡 flow belum diuji di portal |
| 4.3 | Tamu tanpa login redeem `RINABALI01` di beranda portal → sukses | ✅ diuji 10 Des (lalu di-rollback) |
| 4.4 | Kembali ke sisi internal: Opportunity **Redeem - RINABALI01** Closed Won muncul di pipeline + Redemption Accrued (komisi 10%) | ✅ |

Kode untuk skenario ditolak: `DENPASAROLD` (Expired), `WARUNGBTG1` (Suspended), `CIPTAPROMO` (Active tapi lewat tanggal).

---

## Babak 5 — Visibilitas eksekutif & penutup (1:30)

**Pesan inti:** owner melihat performa tim dan pencapaian target secara real-time, tanpa rekap manual.

| Langkah | Layar | Status |
|---|---|---|
| 5.1 | Dashboard **Hall of Fame Sales**: leaderboard sales (bar), total revenue Closed Won (gauge), tabel deal per sales | ✅ ada di org; tampilan belum dicek di browser |
| 5.2 | **Forecasts**: target rep Rp 500 jt/bln vs manager Rp 1 M/bln, Commit/Best Case/Pipeline, rollup ke manager | 🟡 quota & forecast manager sudah diset; rollup belum dicek di browser |
| 5.3 | **Tableau Next** dashboard eksekutif | ❌ belum ada di org; perlu aset dari tim Tableau atau slide `[?]` |
| 5.4 | Penutup: 4 objective → 4 bukti yang baru ditonton | ✅ (slide) |

Meeting 9 Des juga menyebut **Journey Builder**. Fitur itu milik Marketing Cloud, tidak termasuk lingkup deck (Sales Cloud + Tableau), dan tidak ada di org. Saran: tidak dimasukkan.

---

## Persiapan sebelum rekam (org `des26-sdo`)

| # | Item | Kenapa |
|---|---|---|
| 1 | Ganti nama lead demo dengan nama korporat yang netral (sekarang ada "Mas Ganteng", "Sakarep Been", "Sala Saladol", "Haryo Suplo") | Tidak pantas untuk video owner |
| 2 | Skalakan **Commission Statement** (sekarang komisi tiket.com Rp 197,5 miliar, @explorebatang Rp 90,85 miliar), atau jangan sorot kolom nominal | Angka tidak masuk akal untuk klien |
| 3 | Putuskan perbaikan approval (routing nilai deal, akses mobile, label nama orang) atau sesuaikan narasi | Gap dengan deck |
| 4 | Uji geo check-in di HP dengan Salesforce Mobile App, izin lokasi aktif | Belum pernah diuji di org ini |
| 5 | Login user sales: `sales.user.demo@des26.sdo.demo` belum punya password, dan emailnya tidak menerima surat. Opsi: rekam adegan internal sebagai admin, atau aktifkan Login As | Supaya persona sales tampil |
| 6 | Set password user mitra lewat email reset yang sudah dikirim ke inbox Alek | Untuk adegan 4.1 |
| 7 | Uji kirim email Quote PDF dan email pengirim portal | Belum diuji di org ini |
| 8 | Akses guest portal saat ini bisa membaca semua Account/Contact (pilihan Alek, 10 Des). Pertimbangkan dicabut setelah rekam | Keamanan data demo |
| 9 | Hapus data uji yang muncul selama gladi (Quote, Redemption, Opportunity "Redeem - ...") | Pipeline bersih |

## Yang perlu diputuskan bersama Lia

1. CL/GEO/BEO: ambil dari org lama, slide, atau dikeluarkan? (Babak 4a)
2. Tableau Next: ada aset atau slide? (Babak 5.3)
3. Approval: perbaiki dulu atau narasi menyesuaikan? (Babak 3)
4. Mobile Action Discover/Pre-visit/Visit: cukup panel check-in, atau dibangun? (Babak 2)
5. Bahasa narasi.
