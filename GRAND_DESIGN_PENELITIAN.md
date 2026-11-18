# GRAND DESIGN PENELITIAN

---

## Catatan Hasil Audit Repository & Rekonsiliasi Versi

Sebelum menyusun rancangan, seluruh berkas dalam repository telah dipindai dan diaudit dengan mengutamakan versi terbaru sebagai sumber kebenaran utama (*single source of truth*). Berikut adalah hasil penguncian parameter dan pelaporan ketidakkonsistenan yang ditemukan:

1. **Acuan Versi Terbaru:**
   - Dokumen utama terbaru adalah `Draft Proposal Skripsi Afza Muhammad 2404140047.md` (dimodifikasi terakhir `2026-11-17 17:08:20`), selaras dengan `BAB III - Metode Penelitian.md` (`2026-11-06`), `Draft Proposal Skripsi Afza Muhammad 2404140047 - Combined (Aligned).docx` (`2026-11-17 16:49:48`), serta gambar prosedur pada `figures/gambar-3.1-prosedur-penelitian.png` dan `figures/gambar-3.2-alur-pengukuran.png`.
   - Topik lama yang tercatat pada riwayat git awal (`recap research sampai bab 3.md`, yang sudah dihapus di *working tree*) mengenai *Exploratory Data Analysis (EDA) Anomali & Settlement QRIS Berbasis Dashboard BI* telah digantikan sepenuhnya oleh topik terbaru pada seluruh draf aktif.
2. **Ketidakkonsistenan Minor Antardraf (`Latar Belakang`):**
   - `Draft Proposal Skripsi Afza Muhammad 2404140047.md` memuat **4 paragraf revisi terbaru** pada subbab `1.1 Latar Belakang` (menekankan diskrepansi antara adopsi vs efisiensi operasional di lapangan, gesekan titik transaksi/*throughput*, dan kerangka diagnostik *feedback loop*), sedangkan `Combined (Aligned).docx` masih memakai narasi latar belakang yang lebih ringkas. Grand Design ini mengadopsi versi terbaru pada `.md`.
3. **Ketidakkonsistenan Konseptual Bab 2 vs Bab 3 (Asumsi Penyelarasan):**
   - **Notasi dan Status Variabel:** Pada Bab 2 (`2.3 Kerangka Berpikir` dan `Diagram Variabel.png`), tertulis notasi $X_1$ (Jenis QRIS), $X_2$ (Jumlah Langkah), $X_3$ (Hambatan Teknis) $\rightarrow Y_2$ (Efisiensi), serta $X_4$ (Kemudahan), $X_5$ (Kejelasan Informasi), $X_6$ (Kepercayaan) $\rightarrow Y_1$ (Usability). Sementara itu, pada **Bab 3** (`3.4 Variabel Penelitian dan Definisi Operasional`), struktur variabel dikunci ulang secara operasional:
     - **Variabel Kelompok ($X$):** Jenis QRIS (QRIS Statis vs QRIS Dinamis, skala nominal).
     - **Variabel Terikat 1 ($Y_1$):** Efisiensi Pembayaran QRIS dengan empat indikator ($Y_{1a}$ Durasi transaksi, $Y_{1b}$ Jumlah langkah, $Y_{1c}$ Tingkat keberhasilan, $Y_{1d}$ Hambatan).
     - **Variabel Terikat 2 ($Y_2$):** Usability Pembayaran QRIS berupa Skor Komposit *System Usability Scale* (SUS, skala interval 0–100).
     - **Variabel Kontekstual:** Peran pengguna (pelanggan/kasir), pengalaman menggunakan QRIS, jenis perangkat, dan karakteristik UMKM.
   - **Teks Placeholder Bab 2.4:** Subbab `2.4 Pengembangan Hipotesis (Bila Ada)` pada draf `.md`/`.docx` masih memuat teks instruksi dan contoh bawaan dari `2026 - Template Proposal Skripsi.docx` (*Perceived Usefulness* dan *Behavioral Intention*). Dalam Grand Design ini, bagian hipotesis diselaraskan secara ketat dengan **Bab 3 (`3.5 Hipotesis Statistik`)**, yakni hanya menguji perbedaan efisiensi antara QRIS statis dan dinamis ($H_{01}/H_{11}$ durasi, $H_{02}/H_{12}$ jumlah langkah, $H_{03}/H_{13}$ tingkat keberhasilan).
4. **Parameter Lapangan yang Masih Berstatus `[TO BE CONFIRMED]`:**
   - Lokasi spesifik UMKM, periode pelaksanaan pengumpulan data, dan jumlah final UMKM (minimal 2 UMKM per jenis QRIS) pada Bab 3 masih ditandai `[TO BE CONFIRMED]` menunggu izin pemilik UMKM dan kalender akademik.

---

## 1. Identitas & Usulan Judul Penelitian

### 1.1 Identitas Peneliti & Konteks Akademik
- **Nama Peneliti:** Afza Muhammad Chattab El Faiz
- **NIM:** 2404140047
- **Program Studi:** Sarjana Sistem Informasi
- **Fakultas / Institusi:** Fakultas Matematika dan Ilmu Pengetahuan Alam (FMIPA), Universitas Negeri Semarang (UNNES)
- **Bidang Kajian:** Sistem Informasi — Evaluasi Proses Bisnis, Interaksi Manusia–Komputer (*Human–Computer Interaction*), dan *Usability* Sistem Pembayaran Digital pada Sektor UMKM

### 1.2 Usulan Judul Penelitian
- **Judul Utama (Sesuai Draf Terbaru):**
  > **Analisis Efisiensi dan Usability Pembayaran QRIS pada UMKM Menggunakan Usability Testing**
- **Alternatif Judul (Opsi Formulasi yang Mencerminkan Variabel & Metode Repo):**
  1. *Evaluasi Efisiensi Proses dan Usability Pembayaran QRIS Statis dan Dinamis pada UMKM Menggunakan Formative Usability Testing dan System Usability Scale (SUS)*
  2. *Analisis Komparatif Efisiensi Transaksi dan Tingkat Usability Pembayaran QRIS pada UMKM Melalui Pendekatan Mixed Methods*

---

## 2. Latar Belakang & Urgensi Masalah

### 2.1 Konteks Empiris
Percepatan transformasi sistem pembayaran digital di Indonesia didorong oleh kebijakan standardisasi **QRIS (*Quick Response Code Indonesian Standard*)** oleh Bank Indonesia. Sektor Usaha Mikro, Kecil, dan Menengah (UMKM) memegang peranan penting dalam adopsi teknologi pembayaran non-tunai ini guna mempercepat transaksi, meningkatkan keamanan, serta mempermudah pencatatan penjualan (ASPI, 2026; BRI, 2024; Puriati et al., 2023).

Namun, keberhasilan implementasi QRIS tidak cukup diukur dari angka adopsi atau ketersediaan kode QR semata, melainkan dari kelancaran integrasinya dalam operasional bisnis harian di meja kasir. Pengamatan terhadap fenomena lapangan menunjukkan adanya diskrepansi antara ekspektasi efisiensi teknologi dengan realitas operasional. Alur transaksi QRIS di titik penjualan UMKM kerap menghadapi gesekan (*friction*) akibat keterbatasan konektivitas internet, kompleksitas antarmuka aplikasi, kendala komunikasi kasir–pelanggan, serta perbedaan alur prosedural antara **QRIS statis** (pelanggan menginput nominal secara manual) dan **QRIS dinamis** (nominal ditetapkan oleh *merchant*). Hambatan kecil yang berulang pada titik transaksi berpotensi menurunkan kecepatan pemrosesan (*throughput*), memperlambat antrean, dan menurunkan kenyamanan baik bagi kasir maupun pelanggan.

### 2.2 *Research Gap* dan Urgensi Penelitian
Berdasarkan penelusuran literatur di dalam repository (`Tabel 1.1` dan `Reading Activity/`), studi-studi terdahulu mengenai QRIS pada UMKM memiliki keterbatasan metodologis yang jelas:
1. **Dominasi Survei Persepsional:** Studi oleh Kusnandar et al. (2024) dan Yulia et al. (2026) mengukur efisiensi dan efektivitas QRIS menggunakan kuesioner berbasis persepsi responden dengan analisis regresi, bukan melalui pengukuran objektif terhadap proses transaksi yang berlangsung secara *real-time*.
2. **Ketiadaan Instrumen Usability Terstandar & Usability Testing:** Studi kualitatif oleh Puriati et al. (2023) serta Setiawan & Mahyuni (2020) mengeksplorasi peran, persepsi, dan kendala QRIS melalui wawancara dan observasi umum, tetapi belum mengintegrasikan *usability testing* berbasis tugas maupun instrumen *usability* terstandar seperti *System Usability Scale* (SUS).
3. **Keterpisahan Dimensi Efisiensi Objektif dan Persepsi Pengguna:** Merujuk pada ISO 9241-11:2018, *usability* mencakup *effectiveness*, *efficiency*, dan *satisfaction* dalam konteks penggunaan nyata. Hingga kini masih terbatas kajian yang menggabungkan pengamatan empiris atas durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan aktual dengan evaluasi skor SUS serta pendalaman kualitatif pada transaksi langsung di UMKM.

**Urgensi Penelitian:** Penelitian ini menggeser evaluasi dari sekadar "persepsi kemudahan" menjadi "pengukuran empiris proses transaksi" pada kondisi nyata (*field study*). Hasil penelitian berfungsi sebagai *feedback loop* diagnostik bagi pemilik UMKM, kasir, penyedia layanan pembayaran, dan pembuat kebijakan dalam mengoptimalkan prosedur penerimaan QRIS (termasuk pemilihan antara QRIS statis dan dinamis serta perbaikan SOP kasir).

---

## 3. Rumusan Masalah & Pertanyaan Penelitian (*Research Questions*)

Penerapan pembayaran QRIS pada UMKM belum diketahui secara komprehensif tingkat efisiensi proses dan *usability*-nya berdasarkan pengalaman nyata pelanggan maupun kasir pada titik penjualan. Berdasarkan masalah tersebut, dirumuskan empat pertanyaan penelitian (*Research Questions*):

1. **RQ1:** Bagaimana tingkat efisiensi pembayaran QRIS pada UMKM ditinjau dari durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan?
2. **RQ2:** Bagaimana tingkat *usability* pembayaran QRIS pada UMKM ditinjau dari persepsi pelanggan dan kasir menggunakan *System Usability Scale* (SUS)?
3. **RQ3:** Apakah terdapat perbedaan efisiensi pembayaran QRIS antara QRIS statis dan QRIS dinamis pada UMKM?
4. **RQ4:** Rekomendasi perbaikan apa yang dapat diberikan untuk meningkatkan efisiensi dan *usability* pembayaran QRIS pada UMKM?

---

## 4. Tujuan & Manfaat Penelitian

### 4.1 Tujuan Penelitian
Selaras dengan rumusan masalah di atas, penelitian ini memiliki lima tujuan spesifik (sesuai `Bab 1.4` draf proposal):
1. **T1 (Menjawab RQ1):** Menganalisis efisiensi pembayaran QRIS pada UMKM berdasarkan durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami selama proses pembayaran berlangsung.
2. **T2 (Menjawab RQ2):** Menganalisis *usability* pembayaran QRIS pada UMKM menggunakan *System Usability Scale* (SUS) untuk memahami persepsi pelanggan dan kasir mengenai kemudahan, kejelasan informasi, serta kenyamanan penggunaan QRIS.
3. **T3 (Menjawab RQ3):** Membandingkan efisiensi pembayaran antara QRIS statis dan QRIS dinamis pada UMKM berdasarkan durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami.
4. **T4 (Pendukung RQ1 & RQ4):** Mengidentifikasi hambatan teknis dan non-teknis yang terjadi selama proses pembayaran QRIS pada UMKM.
5. **T5 (Menjawab RQ4):** Merumuskan rekomendasi perbaikan proses penerimaan pembayaran QRIS pada UMKM, mencakup rekomendasi terkait jenis QRIS, prosedur layanan kasir, dan kebutuhan pelatihan pengguna.

### 4.2 Manfaat Penelitian
- **Manfaat Teoretis:** Memberikan kontribusi empiris terhadap pengembangan kajian *usability* dan evaluasi proses pada sistem pembayaran digital di bidang Sistem Informasi, khususnya melalui integrasi pengukuran efisiensi proses (*time-on-task*, *step taxonomy*, *completion rate*) dan instrumen *System Usability Scale* (SUS) pada konteks operasional UMKM (Brooke, 1996; ISO, 2018; Sauro & Lewis, 2016).
- **Manfaat Praktis:**
  - **Bagi Pemilik UMKM:** Menjadi bahan evaluasi berbasis data lapangan untuk memilih jenis QRIS yang tepat (statis vs dinamis) serta meningkatkan kelancaran penerimaan pembayaran.
  - **Bagi Kasir UMKM:** Menjadi masukan penyusunan prosedur layanan dan komunikasi pembayaran yang lebih jelas, cepat, dan minim kesalahan.
  - **Bagi Peneliti Selanjutnya:** Menjadi rujukan metodologis bagi studi *field usability testing* pada infrastruktur pembayaran digital.

---

## 5. Ruang Lingkup & Batasan Masalah

Sesuai `Bab 1.2` dan `Bab 3` (`3.2`, `3.6`, `3.10`), ruang lingkup dan batasan penelitian ditetapkan sebagai berikut:

1. **Objek Penelitian:** UMKM yang telah menggunakan **QRIS *Merchant Presented Mode* (MPM)**—baik **QRIS statis** maupun **QRIS dinamis**—selama minimal 3 bulan dan memiliki frekuensi transaksi QRIS yang memadai untuk diamati.
2. **Area & Interaksi:** Pengamatan dibatasi pada transaksi tatap muka di area pembayaran UMKM (meja kasir, area swalayan, atau area pengambilan pesanan). Penelitian **tidak mencakup** transaksi daring (*online*) tanpa interaksi tatap muka pelanggan–kasir.
3. **Subjek Penelitian:** Pelanggan (berusia minimal 17 tahun) dan kasir atau pemilik/pengelola UMKM yang terlibat langsung dalam proses transaksi QRIS dan bersedia memberikan *informed consent*.
4. **Dimensi Pengukuran:**
   - **Efisiensi:** Diukur secara objektif pada level transaksi melalui durasi transaksi (detik, batas maksimal gagal ditetapkan 120 detik), jumlah langkah (mengacu pada taksonomi 12 langkah), tingkat keberhasilan (berhasil mandiri, berhasil dengan bantuan, gagal), serta jenis/frekuensi hambatan teknis dan non-teknis.
   - **Usability:** Diukur pada level individu (pelanggan dan kasir) menggunakan kuesioner *System Usability Scale* (SUS) 10 item berbahasa Indonesia.
5. **Batasan Privasi & Minimalisasi Data (*Data Minimization*):** Penelitian **tidak mengumpulkan** nominal transaksi per pelanggan, identitas pribadi pelanggan (nama, nomor telepon, alamat, media sosial), nomor referensi transaksi, maupun data rekening UMKM. Dokumentasi visual tidak diarahkan ke wajah, layar ponsel pribadi, atau struk pelanggan.
6. **Batasan Generalisasi & Desain Komparatif:** Penelitian ini merupakan studi lapangan non-eksperimental; peneliti tidak memanipulasi jenis QRIS maupun nominal transaksi. Hasil bersifat generalisasi analitis terhadap konsep efisiensi dan *usability* pada UMKM objek penelitian, **bukan generalisasi statistik** untuk seluruh UMKM di Indonesia.
7. **Parameter Menunggu Konfirmasi (`[TO BE CONFIRMED]`):** Lokasi geografis spesifik UMKM, periode tanggal pelaksanaan lapangan, dan jumlah final UMKM (target minimal 2 UMKM per jenis QRIS).

---

## 6. Landasan Teori & Penelitian Terdahulu (*State of the Art*)

### 6.1 Kerangka Teoretik Kunci
1. **Sistem Informasi (Laudon & Laudon, 2022):** Kombinasi manusia, proses, data, teknologi, dan konteks organisasi. Dalam ekosistem UMKM, pembayaran QRIS adalah komponen sistem informasi yang menghubungkan pelanggan, kasir, aplikasi pembayaran, dan proses verifikasi/pencatatan transaksi.
2. **QRIS *Merchant Presented Mode* (ASPI, 2026; BRI, 2024):** Standar kode QR nasional yang memungkinkan interoperabilitas antarpenyelenggara jasa pembayaran. Pada **QRIS statis**, kode QR bersifat tetap dan pelanggan harus memasukkan nominal transaksi secara manual; pada **QRIS dinamis**, nominal dibuat otomatis oleh sistem *merchant* untuk setiap transaksi sehingga pelanggan cukup memeriksa, memilih metode, dan mengotorisasi.
3. **Usability & Efisiensi Proses (ISO 9241-11:2018):** *Usability* didefinisikan sebagai sejauh mana sistem dapat digunakan oleh pengguna tertentu untuk mencapai tujuan dengan *effectiveness* (akurasi dan kelengkapan tujuan), *efficiency* (sumber daya yang dikeluarkan: waktu, usaha, dan langkah interaksi), dan *satisfaction* (kenyamanan dan penerimaan pengguna) dalam konteks penggunaan nyata.
4. **System Usability Scale — SUS (Brooke, 1996; Bangor et al., 2008, 2009; Lewis & Sauro, 2009; Sauro & Lewis, 2016; Lewis, 2018):** Instrumen evaluasi *usability* berupa 10 item skala Likert 1–5 (5 item positif ganjil, 5 item negatif genap) yang dikonversi menjadi skor komposit 0–100. Skor acuan rata-rata lintas studi adalah **68**; skor **75–85** dikategorikan *baik*, **86–100** *sangat baik*, **51–67** *di bawah rata-rata*, dan **0–50** *kurang*.

### 6.2 Sintesis Penelitian Terdahulu (*State of the Art*)

| No. | Peneliti & Tahun | Metode | Fokus / Variabel | Temuan Utama | Keterbatasan / *Research Gap* |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Setiawan & Mahyuni (2020) | Kualitatif (wawancara semi-terstruktur 16 UMKM di Denpasar, TAM & TPB) | Persepsi manfaat, kemudahan, pengaruh sosial, hambatan adopsi | UMKM memersepsikan QRIS mudah digunakan dan meminimalkan kontak fisik; adopsi dipengaruhi persepsi positif dan hambatan terpersepsi | Fokus pada intensi adopsi dan persepsi kualitatif; belum mengukur durasi/langkah transaksi aktual maupun skor SUS |
| 2 | Yuliati & Handayani (2021) | Pengabdian / pendampingan penggunaan QRIS pada UMKM | Implementasi dan literasi penggunaan aplikasi digital QRIS | Pendampingan membantu UMKM beralih ke pembayaran digital secara lebih efektif dan efisien | Tidak dirancang sebagai evaluasi empiris terukur dengan protokol *usability testing* |
| 3 | Puriati, Sugiartana, & Mertaningrum (2023) | Kualitatif (observasi, wawancara, dokumentasi pada UMKM di Karangasem) | Peran QRIS, kendala penerapan, dan efektivitas | QRIS memberi kemudahan, efisiensi, dan transparansi laporan; kendala utama berupa literasi masyarakat dan jaringan internet | Belum memakai *usability testing* maupun instrumen terstandar (SUS); efisiensi belum diukur melalui metrik durasi & langkah |
| 4 | Kusnandar, Sari, & Sahroni (2024) | Kuantitatif (kuesioner & analisis regresi pada UMKM di Tasikmalaya) | Persepsi manfaat, kemudahan penggunaan, efisiensi pembayaran digital | Persepsi manfaat dan kemudahan berpengaruh terhadap efisiensi pembayaran digital | Efisiensi diukur melalui persepsi responden pada kuesioner, bukan observasi durasi, langkah, keberhasilan, dan hambatan aktual |
| 5 | Yulia, Syamsidar, & Rusnaidi (2026) | Kuantitatif (kuesioner & regresi pada UMKM kuliner di Banda Aceh) | Efektivitas QRIS, kemudahan, keamanan, kecepatan, dampak usaha, kepuasan | QRIS dinilai efektif, mudah, cepat, aman, dan berdampak positif terhadap usaha | Menilai efektivitas dari persepsi survei; belum mengevaluasi alur pembayaran secara langsung di titik penjualan |

### 6.3 Kerangka Operasional Variabel & Hipotesis Statistik
Mengacu pada `Bab 3.4` dan `Bab 3.5` (hasil penyelarasan terbaru):
- **Variabel Kelompok ($X$):** Jenis QRIS (Statis vs Dinamis) — Nominal.
- **Variabel Terikat 1 ($Y_1$ — Efisiensi):**
  - $Y_{1a}$: Durasi transaksi (Rasio, detik)
  - $Y_{1b}$: Jumlah langkah transaksi (Rasio, cacah langkah berdasarkan taksonomi 12 langkah)
  - $Y_{1c}$: Tingkat keberhasilan transaksi (Rasio, persentase berhasil mandiri/berhasil dengan bantuan/gagal)
  - $Y_{1d}$: Hambatan transaksi (Nominal/Rasio: kategori teknis & non-teknis, frekuensi, durasi hambatan)
- **Variabel Terikat 2 ($Y_2$ — Usability):** Skor Komposit SUS (Interval, 0–100) dari 10 item indikator reflektif.
- **Hipotesis Statistik (Khusus RQ3 — Komparasi QRIS Statis vs Dinamis, $\alpha = 0{,}05$ dua sisi):**
  - **Durasi Transaksi:** $H_{01}$ (tidak ada perbedaan rata-rata durasi) vs $H_{11}$ (terdapat perbedaan rata-rata durasi).
  - **Jumlah Langkah:** $H_{02}$ (tidak ada perbedaan rata-rata jumlah langkah) vs $H_{12}$ (terdapat perbedaan rata-rata jumlah langkah).
  - **Tingkat Keberhasilan:** $H_{03}$ (tidak ada perbedaan proporsi keberhasilan) vs $H_{13}$ (terdapat perbedaan proporsi keberhasilan).

---

## 7. Metodologi & Desain Penelitian

### 7.1 Pendekatan dan Jenis Penelitian
- **Pendekatan:** *Mixed Methods* dengan desain **Explanatory Sequential** (Creswell & Plano Clark, 2018; Fetters et al., 2013). Data kuantitatif dikumpulkan dan dianalisis terlebih dahulu untuk mengukur efisiensi dan *usability* secara objektif, kemudian data kualitatif (wawancara semi-terstruktur dan catatan lapangan) dikumpulkan untuk menjelaskan pola kuantitatif, akar penyebab hambatan, serta pengalaman pengguna. Kedua data diintegrasikan pada tahap interpretasi melalui ***joint display***.
- **Jenis Penelitian:** Evaluatif deskriptif dengan **studi lapangan (*field study*)** non-eksperimental pada meja kasir/area pembayaran nyata (tanpa transaksi fiktif).
- **Pendekatan Usability Testing:** *Formative task-based usability testing* (Nielsen, 1994; Rubin & Chisnell, 2008; Tullis & Albert, 2013) dengan pengamat pasif dan *retrospective probing* singkat setelah transaksi selesai (menghindari *concurrent think-aloud* sebagai prosedur utama agar tidak mengganggu antrean dan transaksi nyata).

### 7.2 Alur / Tahapan Penelitian (*Research Workflow*)
Mengacu pada `Bab 3.1.3` dan `figures/gambar-3.1-prosedur-penelitian.png`, penelitian dilaksanakan dalam **9 tahap** yang terbagi ke dalam tiga fase utama (Persiapan, Pelaksanaan, dan Analisis):

```mermaid
graph TD
    A[Fase Persiapan - Tahap 1: Studi Pendahuluan dan Kajian Literatur] --> B[Tahap 2: Penyusunan Instrumen Penelitian]
    B --> C[Tahap 3: Uji Coba Instrumen dan Perbaikan]
    C --> D[Tahap 4: Penentuan UMKM dan Partisipan secara Purposif]
    D --> E[Fase Pelaksanaan - Tahap 5: Pengumpulan Data Kuantitatif - Observasi Transaksi dan Kuesioner SUS]
    E --> F[Tahap 6: Analisis Awal Kuantitatif - Deskriptif, Skor SUS, dan Kasus Ekstrem]
    F --> G[Tahap 7: Pengumpulan Data Kualitatif - Wawancara Semi-Terstruktur dan Catatan Lapangan]
    G --> H[Fase Analisis - Tahap 8: Analisis Tematik Kualitatif dan Integrasi Joint Display]
    H --> I[Tahap 9: Perumusan Rekomendasi Matriks Dampak-Upaya dan Pelaporan]
```

**Alur Komparasi Pengukuran Transaksi QRIS Statis vs Dinamis (Mengacu `figures/gambar-3.2-alur-pengukuran.png`):**
- **Titik Awal:** Saat kasir menyatakan total pembayaran atau pelanggan mulai membuka aplikasi pembayaran (mana yang lebih dahulu).
- **Taksonomi 12 Langkah:** (1) Buka aplikasi $\rightarrow$ (2) Pilih menu QR $\rightarrow$ (3) Arahkan kamera $\rightarrow$ (4) Tunggu terbaca $\rightarrow$ (5) **Masukkan nominal (khusus QRIS statis; dilewati pada QRIS dinamis)** $\rightarrow$ (6) Periksa nominal & merchant $\rightarrow$ (7) Pilih metode bayar $\rightarrow$ (8) Konfirmasi $\rightarrow$ (9) Otorisasi PIN/biometrik $\rightarrow$ (10) Tunggu proses $\rightarrow$ (11) Terima bukti $\rightarrow$ (12) Tunjukkan ke kasir.
- **Titik Akhir:** Aplikasi menampilkan konfirmasi berhasil dan kasir memverifikasi pembayaran diterima (batas waktu maksimal 120 detik sebelum dikategorikan gagal).

### 7.3 Populasi, Teknik Sampling, dan Ukuran Sampel
1. **Populasi Dua Tingkat:** Populasi transaksi (seluruh transaksi QRIS pada UMKM terpilih) dan populasi pengguna (pelanggan & kasir/pengelola UMKM).
2. **Teknik Sampling:**
   - **UMKM:** *Purposive sampling* (minimal **2 UMKM per jenis QRIS** dengan karakteristik sektor/kompleksitas sebanding; jumlah final `[TO BE CONFIRMED]`).
   - **Transaksi:** *Consecutive sampling* pada beberapa hari dan jam operasional berbeda (jam sibuk dan jam sepi).
   - **Responden SUS:** *Purposive-convenience sampling* setelah transaksi selesai.
   - **Informan Wawancara:** *Purposive maximum variation sampling* (pelanggan dan kasir, pengguna statis dan dinamis, variasi pengalaman).
3. **Target Ukuran Sampel & Justifikasi:**
   - **Transaksi:** Minimal **30 transaksi per jenis QRIS (total minimal 60 transaksi)** sebagai batas operasional lapangan; diupayakan hingga **64 transaksi per kelompok** (total 128 transaksi) berdasarkan perhitungan *a priori power analysis* uji-t dua sisi ($\alpha = 0{,}05$, *power* $= 0{,}80$, Cohen's $d = 0{,}50$; Cohen, 1988).
   - **Responden SUS:** Minimal **20 pelanggan dan 20 kasir/pengelola** (galat baku $\approx 3{,}8$ poin, CI 95% $\approx \pm 7{,}5$ poin; melampaui aturan formatif $10 \pm 2$ Hwang & Salvendy, 2010).
   - **Informan Wawancara:** Minimal **6 informan per kelompok** (pelanggan dan kasir/pengelola) dan dilanjutkan hingga mencapai *data saturation* (Guest et al., 2006).

### 7.4 Teknik Pengumpulan Data, Instrumen, & Keabsahan Data
- **Instrumen Pengumpulan Data:**
  1. **Protokol & Lembar Observasi Transaksi** (*stopwatch* / perekaman video area transaksi tanpa wajah, lembar taksonomi 12 langkah, lembar klasifikasi 7 subkategori hambatan teknis & non-teknis pada `Tabel 3.6`, catatan lapangan).
  2. **Kuesioner SUS Berbahasa Indonesia** (`Tabel 3.7`, 10 item skala Likert 1–5, disertai versi asli Inggris untuk ketertelusuran).
  3. **Pedoman Wawancara Semi-Terstruktur** (durasi 20–30 menit, mencakup 7 topik pengalaman, kejelasan, kepercayaan, hambatan, strategi mitigasi, dan saran perbaikan).
  4. **Dokumentasi Non-Sensitif** (tata letak area kasir, tampilan kode QR tanpa identitas, SOP pembayaran UMKM).
- **Uji Coba & Keabsahan Data:**
  - **Uji Coba Instrumen:** Dilakukan pada 1 UMKM dan sejumlah kecil partisipan di luar sampel utama.
  - **Keabsahan Kuantitatif:** Telaah ahli/*back translation* item SUS; reliabilitas internal dengan *Cronbach's alpha* (setelah data terkumpul); kesepakatan dua pengamat independen menggunakan **Cohen's kappa** ($\kappa$) untuk kategori keberhasilan/hambatan dan selisih waktu untuk durasi.
  - **Keabsahan Kualitatif (Lincoln & Guba, 1985):** Kredibilitas (triangulasi observasi–wawancara–dokumentasi & *member checking*), transferabilitas (*thick description*), dependabilitas (*audit trail*), dan konfirmabilitas (refleksivitas peneliti).

### 7.5 Teknik Analisis Data & Metrik Evaluasi
1. **Pembersihan Data & Sensitivitas:** Pemeriksaan kelengkapan, deteksi duplikasi, serta penelusuran *outlier* melalui catatan lapangan (dilaporkan analisis dengan dan tanpa *outlier* sebagai analisis sensitivitas).
2. **Analisis Deskriptif Efisiensi (`RQ1`):** *Mean*, median, simpangan baku, minimum, maksimum, CI 95% untuk durasi & langkah; persentase tingkat keberhasilan ($\text{berhasil} / \text{total} \times 100\%$); tabulasi frekuensi & persentase kategori hambatan.
3. **Penghitungan & Interpretasi Skor SUS (`RQ2`):**
   $$\text{Skor SUS} = \left( \sum_{i=1}^{5} (R_{2i-1} - 1) + \sum_{i=1}^{5} (5 - R_{2i}) \right) \times 2{,}5$$
   Dilaporkan *mean*, median, SD, min–maks, dan CI 95% per kelompok (pelanggan dan kasir), diinterpretasikan terhadap skala acuan `Tabel 3.8` (Sauro & Lewis, 2016; Bangor et al., 2009), serta perbandingan eksploratif antar kelompok pengguna (Mann-Whitney U jika tidak normal).
4. **Uji Komparasi QRIS Statis vs Dinamis (`RQ3`):**
   - Uji asumsi: **Shapiro-Wilk** (normalitas) dan **Levene** (homogenitas varians).
   - Durasi & jumlah langkah: **Uji-t independen** (jika normal & homogen) atau **Mann-Whitney U** (non-parametrik); opsi analisis tambahan **uji-t berpasangan / Wilcoxon** jika dapat dipasangkan dalam UMKM yang sama.
   - Tingkat keberhasilan: **Chi-square** atau **Fisher exact test** (jika frekuensi harapan sel $< 5$).
   - **Ukuran Efek (*Effect Size*):** Cohen's $d$ (uji-t), $r = Z/\sqrt{N}$ (Mann-Whitney), dan Cramér's $V$ (Chi-square).
   - **Pemeriksaan Ketahanan:** Koreksi **Bonferroni** ($\alpha = 0{,}05 / 3 \approx 0{,}017$) dilaporkan bersama hasil utama $\alpha = 0{,}05$.
5. **Analisis Kualitatif & Integrasi (`RQ4`):**
   - **Analisis Tematik 6 Tahap** (Braun & Clarke, 2006) dan alur kondensasi/penyajian/penarikan kesimpulan (Miles et al., 2014).
   - **Integrasi *Joint Display*:** Mempertemukan statistik efisiensi & skor SUS dengan kutipan wawancara (termasuk menjelaskan kontradiksi temuan bila ada).
   - **Perumusan Rekomendasi:** Diprioritaskan menggunakan **Matriks Dampak–Upaya (*Impact–Effort Matrix*)** yang tertelusur langsung ke temuan empiris.

---

## 8. Matriks Rancangan Penelitian (*Research Matrix*)

| Rumusan Masalah (*Research Questions*) | Tujuan Penelitian | Sumber Data & Variabel | Metode Analisis | Output yang Diharapkan |
| :--- | :--- | :--- | :--- | :--- |
| **RQ1:** Bagaimana tingkat efisiensi pembayaran QRIS pada UMKM ditinjau dari durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan? | **T1:** Menganalisis efisiensi pembayaran QRIS berdasarkan durasi, langkah, keberhasilan, dan hambatan.<br>**T4:** Mengidentifikasi hambatan teknis dan non-teknis. | **Sumber:** Observasi langsung transaksi QRIS (min. 60 transaksi; ideal 128 transaksi), catatan lapangan.<br>**Variabel ($Y_1$):** Durasi ($Y_{1a}$, detik), Jumlah langkah ($Y_{1b}$, taksonomi 12 langkah), Tingkat keberhasilan ($Y_{1c}$, %), Hambatan ($Y_{1d}$, teknis & non-teknis). | Statistik deskriptif (*mean*, median, SD, min–maks, CI 95%), perhitungan proporsi keberhasilan, pengodean & tabulasi frekuensi kategori hambatan. | Profil empiris efisiensi pembayaran QRIS pada UMKM beserta peta distribusi frekuensi hambatan teknis dan non-teknis. |
| **RQ2:** Bagaimana tingkat *usability* pembayaran QRIS pada UMKM ditinjau dari persepsi pelanggan dan kasir? | **T2:** Menganalisis *usability* pembayaran QRIS menggunakan SUS untuk memahami persepsi pelanggan dan kasir. | **Sumber:** Kuesioner SUS 10 item pascatransaksi dari min. 20 pelanggan dan 20 kasir/pengelola UMKM.<br>**Variabel ($Y_2$):** Skor komposit SUS (interval 0–100) + item diagnostik & profil kontekstual. | Formula konversi skor SUS (0–100), statistik deskriptif, CI 95%, reliabilitas *Cronbach's alpha*, interpretasi acuan `Tabel 3.8`, serta eksplorasi perbandingan pelanggan vs kasir (Mann-Whitney U / uji-t). | Profil tingkat *usability* (skor & kategori SUS) dari sudut pandang pelanggan dan kasir beserta identifikasi item SUS terlemah secara diagnostik. |
| **RQ3:** Apakah terdapat perbedaan efisiensi pembayaran QRIS antara QRIS statis dan QRIS dinamis pada UMKM? | **T3:** Membandingkan efisiensi pembayaran antara QRIS statis dan QRIS dinamis pada UMKM. | **Sumber:** Observasi transaksi terklasifikasi pada minimal 2 UMKM per jenis QRIS.<br>**Variabel:** Variabel kelompok ($X$: QRIS statis vs dinamis) dan Variabel terikat ($Y_{1a}$ durasi, $Y_{1b}$ langkah, $Y_{1c}$ keberhasilan). | Uji normalitas (Shapiro-Wilk), homogenitas (Levene), uji-t independen / Mann-Whitney U (atau *paired*/Wilcoxon), Chi-square / Fisher exact, *effect size* (Cohen's $d$, $r$, Cramér's $V$), serta koreksi Bonferroni ($\alpha \approx 0{,}017$). | Hasil uji hipotesis komparatif ($H_{01}$–$H_{03}$), signifikansi statistik, dan besaran efek perbedaan efisiensi antara QRIS statis dan QRIS dinamis. |
| **RQ4:** Rekomendasi perbaikan apa yang dapat diberikan untuk meningkatkan efisiensi dan *usability* pembayaran QRIS pada UMKM? | **T4 & T5:** Mengidentifikasi akar hambatan dan merumuskan rekomendasi perbaikan jenis QRIS, SOP kasir, serta pelatihan pengguna. | **Sumber:** Wawancara semi-terstruktur (min. 6 pelanggan & 6 kasir hingga *saturation*), catatan lapangan, dokumentasi, serta hasil kuantitatif RQ1–RQ3. | Analisis tematik 6 tahap (Braun & Clarke, 2006), triangulasi data, integrasi *joint display*, dan pemetaan prioritas menggunakan *impact–effort matrix*. | *Joint display* temuan terintegrasi dan paket rekomendasi perbaikan operasional pembayaran QRIS UMKM yang terprioritisasi berdasarkan dampak dan upaya. |

---

## 9. Rencana Jadwal Pelaksanaan (*Timeline*)

Jadwal berikut disusun berdasarkan `Tabel 3.1 Timeline Rencana Penelitian` dalam `Draft Proposal Skripsi Afza Muhammad 2404140047.md` dan `BAB III - Metode Penelitian.md` dengan estimasi durasi relatif **10 minggu** (tanggal kalender definitif menunggu konfirmasi izin lokasi UMKM dan kalender akademik):

| Tahap | Fase | Kegiatan Utama | Luaran (*Deliverables*) | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 | M9 | M10 |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | Persiapan | Studi pendahuluan dan kajian literatur | Kerangka konseptual, definisi operasional, dan indikator | █ | █ | | | | | | | | |
| **2** | Persiapan | Penyusunan instrumen penelitian | Protokol observasi, kuesioner SUS, pedoman wawancara, *informed consent* | | █ | █ | | | | | | | |
| **3** | Persiapan | Uji coba instrumen dan perbaikan | Instrumen final tervalidasi dan catatan revisi instrumen | | | █ | █ | | | | | | |
| **4** | Persiapan | Penentuan UMKM dan partisipan | Daftar UMKM (statis & dinamis) dan partisipan berizin | | | | █ | | | | | | |
| **5** | Pelaksanaan | Pengumpulan data kuantitatif lapangan | Dataset durasi, langkah, keberhasilan, hambatan, dan skor SUS | | | | █ | █ | █ | | | | |
| **6** | Pelaksanaan | Analisis awal data kuantitatif | Statistik deskriptif, uji komparasi awal, daftar kasus ekstrem | | | | | | █ | █ | | | |
| **7** | Pelaksanaan | Pengumpulan data kualitatif | Transkrip wawancara *verbatim* anonim dan catatan lapangan | | | | | | | █ | █ | | |
| **8** | Analisis | Analisis kualitatif dan integrasi | Tema kualitatif, *joint display*, dan interpretasi terpadu | | | | | | | | █ | █ | |
| **9** | Analisis | Perumusan rekomendasi dan pelaporan | *Impact–effort matrix* rekomendasi dan draf laporan akhir | | | | | | | | | █ | █ |

---

## 10. Pedoman Gaya Penulisan Akademik & Mitigasi Similaritas (Anti-Turnitin)

Untuk memastikan keaslian karya tulis, menurunkan indeks kesamaan (*similarity index*) pada pengujian Turnitin, serta menjaga mutu keterbacaan naskah akademik berbahasa Indonesia sesuai kaidah Pedoman Umum Ejaan Bahasa Indonesia (PUEBI/EYD V), seluruh draf dan bab dalam penelitian ini wajib mematuhi standar gaya bahasa dan eliminasi frasa klise (*boilerplate*) sebagai berikut:

### 10.1 Tabel Pemetaan Frasa Klise dan Padanan Pengganti

| No. | Frasa Klise / Sering Terdeteksi Turnitin | Padanan Pengganti yang Direkomendasikan |
| :-- | :--- | :--- |
| 1 | Oleh karena itu | Atas dasar tersebut |
| 2 | Selain itu | Di samping hal tersebut |
| 3 | Dengan demikian | Maka dari itu |
| 4 | Tidak hanya itu | Lebih lanjut |
| 5 | Selanjutnya | Tahap berikutnya |
| 6 | Dalam hal ini | Pada konteks tersebut |
| 7 | Pada dasarnya | Secara umum |
| 8 | Seiring dengan perkembangan | Mengikuti perubahan yang terjadi |
| 9 | Hal tersebut disebabkan oleh | Kondisi tersebut terjadi karena |
| 10 | Sebagai salah satu upaya | Sebagai bentuk usaha |
| 11 | Menurut pendapat | Sebagaimana dijelaskan oleh |
| 12 | Berdasarkan penjelasan tersebut | Mengacu pada pemaparan tersebut |
| 13 | Berdasarkan uraian diatas / di atas | Merujuk pada penjelasan sebelumnya |
| 14 | Berdasarkan hasil penelitian | Dari temuan penelitian ini |
| 15 | Hasil penelitian menunjukkan | Temuan studi memperlihatkan |
| 16 | Dalam penelitian ini | Pada studi yang dilakukan |
| 17 | Bertujuan untuk mengetahui | Dilakukan untuk mengidentifikasi |
| 18 | Hal ini menunjukkan bahwa | Temuan tersebut mengindikasikan bahwa |
| 19 | Dapat dilihat bahwa | Hal tersebut terlihat dari |
| 20 | Dapat dikatakan bahwa | Hal ini dapat diartikan bahwa |
| 21 | Dapat disimpulkan bahwa | Kesimpulan yang diperoleh adalah |
| 22 | Memiliki pengaruh terhadap | Berpengaruh pada |
| 23 | Sangat penting untuk | Memegang peran penting dalam |
| 24 | Salah satu faktor yang memengaruhi | Salah satu aspek yang berperan dalam |
| 25 | Untuk mencapai tujuan tersebut | Guna mewujudkan tujuan tersebut |

### 10.2 Aturan Penggunaan dan Penerapan Kontekstual

1. **Penggantian Kontekstual (Bukan Blind Replace):**
   - Substitusi frasa wajib memperhatikan struktur gramatikal, posisi sintaksis dalam kalimat (awal, tengah, atau akhir klausa), serta kelogisan makna.
   - Kata *"selanjutnya"* yang bermakna waktu/tahapan dalam prosedur diganti dengan *"tahap berikutnya"*, namun apabila merujuk pada subjek seperti *"peneliti selanjutnya"*, maka diselaraskan secara alami menjadi *"peneliti berikutnya"* atau *"peneliti di masa mendatang"*.
2. **Kepatuhan Terhadap PUEBI dan EYD Edisi V:**
   - Konjungsi antarkalimat di awal kalimat wajib diawali huruf kapital dan diikuti tanda koma (misalnya: *"Atas dasar tersebut, ..."*, *"Di samping hal tersebut, ..."*, *"Maka dari itu, ..."*).
   - Penggunaan di tengah kalimat disesuaikan dengan fungsi intrakalimat tanpa penambahan tanda baca yang menyalahi kaidah.
3. **Penjagaan Integritas Notasi, Sitasi, dan Rumus:**
   - Dilarang mengubah teks yang berada dalam kutipan langsung (*direct quotation*), entri daftar pustaka, notasi variabel ($X, Y_1, Y_2$), simbol matematika/statistik ($H_0, H_1, \alpha, \beta$), maupun penamaan resmi instrumen (*System Usability Scale*).
4. **Variasi Diksi dan Kohesi Antarparagraf:**
   - Penulis diharapkan tidak terpaku pada satu padanan secara monoton agar tidak membentuk pola klise baru, melainkan memilih variasi diksi akademik yang menjaga kohesi argumen dan alur bernalar yang kritis.

---

## Daftar Pustaka Rujukan Inti (Terkonfirmasi di Repository)
- Asosiasi Sistem Pembayaran Indonesia [ASPI]. (2026). *Standardisasi QRIS dan pedoman implementasi merchant MPM*. ASPI.
- Bangor, A., Kortum, P. T., & Miller, J. T. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human–Computer Interaction, 24*(6), 574–594.
- Bangor, A., Kortum, P., & Miller, J. (2009). Determining what individual SUS scores mean: Adding an adjective rating scale. *Journal of Usability Studies, 4*(3), 114–123.
- Bank Rakyat Indonesia [BRI]. (2024). *Transformasi transaksi non-tunai melalui QRIS pada ekosistem UMKM*. BRI.
- Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology, 3*(2), 77–101.
- Brooke, J. (1996). SUS: A “quick and dirty” usability scale. Dalam *Usability evaluation in industry* (hlm. 189–194). Taylor & Francis.
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46.
- Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum.
- Creswell, J. W., & Plano Clark, V. L. (2018). *Designing and conducting mixed methods research* (3rd ed.). SAGE.
- Fetters, M. D., Curry, L. A., & Creswell, J. W. (2013). Achieving integration in mixed methods designs—Principles and practices. *Health Services Research, 48*(6pt2), 2134–2156.
- Field, A. (2018). *Discovering statistics using IBM SPSS Statistics* (5th ed.). SAGE.
- Guest, G., Bunce, A., & Johnson, L. (2006). How many interviews are enough? An experiment with data saturation and variability. *Field Methods, 18*(1), 59–82.
- Hwang, W., & Salvendy, G. (2010). Number of people required for usability evaluation: The 10±2 rule. *Communications of the ACM, 53*(5), 130–133.
- International Organization for Standardization. (2018). *ISO 9241-11:2018 Ergonomics of human–system interaction—Part 11: Usability: Definitions and concepts*.
- Kusnandar, D. L., Sari, M., & Sahroni, A. (2024). Efektivitas dan persepsi kemudahan penggunaan QRIS pada usaha mikro dan kecil. *Jurnal Manajemen dan Bisnis, 12*(2), 145–158.
- Laudon, K. C., & Laudon, J. P. (2022). *Management information systems: Managing the digital firm* (17th ed.). Pearson.
- Lewis, J. R. (2018). The System Usability Scale: Past, present, and future. *International Journal of Human–Computer Interaction, 34*(7), 577–590.
- Lewis, J. R., & Sauro, J. (2009). The factor structure of the System Usability Scale. Dalam *Human centered design* (hlm. 94–103). Springer.
- Lincoln, Y. S., & Guba, E. G. (1985). *Naturalistic inquiry*. SAGE.
- Miles, M. B., Huberman, A. M., & Saldaña, J. (2014). *Qualitative data analysis: A methods sourcebook* (3rd ed.). SAGE.
- Nielsen, J. (1994). *Usability engineering*. Morgan Kaufmann.
- Puriati, D., Sugiartana, I. W., & Mertaningrum, N. L. P. (2023). Peran QRIS dalam peningkatan efisiensi transaksi dan kendala penerapannya pada UMKM. *Jurnal Riset Akuntansi dan Keuangan, 11*(1), 55–68.
- Rubin, J., & Chisnell, D. (2008). *Handbook of usability testing* (2nd ed.). Wiley.
- Sauro, J., & Lewis, J. R. (2016). *Quantifying the user experience: Practical statistics for user research* (2nd ed.). Morgan Kaufmann.
- Setiawan, I. W. A., & Mahyuni, L. P. (2020). QRIS di mata UMKM: Eksplorasi persepsi dan intensi UMKM menggunakan QRIS. *E-Jurnal Ekonomi dan Bisnis Universitas Udayana, 9*(10), 921–946.
- Shapiro, S. S., & Wilk, M. B. (1965). An analysis of variance test for normality (complete samples). *Biometrika, 52*(3–4), 591–611.
- Tullis, T., & Albert, B. (2013). *Measuring the user experience* (2nd ed.). Morgan Kaufmann.
- Yulia, Syamsidar, & Rusnaidi. (2026). Efektivitas penggunaan QRIS sebagai alat transaksi pembayaran digital pada UMKM. *Jurnal Sistem Informasi Bisnis, 14*(1), 33–42.
- Yuliati, T., & Handayani, T. (2021). Pendampingan penggunaan aplikasi digital QRIS sebagai alat pembayaran pada UMKM. *Community Development Journal, 2*(3), 811–816.
