![][image1]

**Analisis Efisiensi dan Usability Pembayaran QRIS pada UMKM Menggunakan Usability Testing**

# **HALAMAN JUDUL** {#halaman-judul}

**Proposal Skripsi**

diajukan sebagai salah satu syarat untuk memperoleh gelar

Sarjana Komputer

oleh

Afza Muhammad Chattab El Faiz

2404140047

**PROGRAM STUDI SARJANA SISTEM INFORMASI**

**FAKULTAS MATEMATIKA DAN ILMU PENGETAHUAN ALAM**

**UNIVERSITAS NEGERI SEMARANG**

**SEMARANG, TAHUN**

# **PERSETUJUAN PEMBIMBING** {#persetujuan-pembimbing}

Skripsi berjudul “Analisis Efisiensi dan Usability Pembayaran QRIS pada UMKM Menggunakan Usability Testing” yang disusun oleh:

nama : Afza Muhammad Chattab El Faiz

NIM : 2404140047

Prodi/Fakultas : Sarjana Sistem Informasi / Fakultas Matematika dan Ilmu Pengetahuan Alam

telah disetujui untuk diajukan ke penilaian proposal skripsi.

Semarang, xx xxxxxxxxx 202x  
Pembimbing

Nama  
NIP

# **DAFTAR ISI** {#daftar-isi}

[HALAMAN JUDUL 1](#halaman-judul)

[PERSETUJUAN PEMBIMBING 2](#persetujuan-pembimbing)

[DAFTAR ISI 3](#daftar-isi)

[DAFTAR TABEL 5](#daftar-tabel)

[DAFTAR GAMBAR 6](#daftar-gambar)

[BAB 1 PENDAHULUAN 1](#pendahuluan)

[1.1 Latar Belakang 1](#latar-belakang)

[1.2 Batasan Masalah 2](#batasan-masalah)

[1.3 Rumusan Masalah 2](#rumusan-masalah)

[1.4 Tujuan Penelitian 3](#tujuan-penelitian)

[1.5 Manfaat Penelitian 3](#manfaat-penelitian)

[a. Manfaat Teoretis 4](#heading=)

[Penelitian ini diharapkan memberikan kontribusi terhadap pengembangan kajian usability pada sistem pembayaran digital, khususnya penerapan SUS dan pengukuran efisiensi proses pada konteks UMKM. Penggunaan SUS sebagai instrumen evaluasi usability telah banyak diterapkan pada berbagai sistem interaksi manusia-komputer (Brooke, 1996; Sauro & Lewis, 2016). 4](#heading=)

[b. Manfaat Praktis 4](#heading=)

[1.6 Kebaruan Penelitian 4](#kebaruan-penelitian)

[a. Sintesis Kebaruan 6](#sintesis-kebaruan)

[BAB 2 KAJIAN PUSTAKA 8](#kajian-pustaka)

[2.1 Tinjauan Pustaka 8](#tinjauan-pustaka)

[2.2 Landasan Teoretik 8](#landasan-teoretik)

[2.2.1 Sistem Informasi 8](#heading=)

[2.2.2 QRIS 9](#heading=)

[2.2.3 Usability 9](#heading=)

[2.2.4 System Usability Scale 9](#heading=)

[2.2.5 Efisiensi Proses 9](#efisiensi-proses)

[2.3 Kerangka Berpikir 10](#heading=)

[2.3.1 Kerangka berpikir dapat memuat 10](#heading=)

[2.4 Pengembangan Hipotesis (Bila Ada) 10](#heading=)

[Contoh 10](#heading=)

[BAB 3 METODE PENELITIAN](#metode-penelitian)

[3.1 Pendekatan, Jenis, dan Prosedur Penelitian](#31-pendekatan-jenis-dan-prosedur-penelitian)

[3.2 Lokasi Penelitian](#32-lokasi-penelitian)

[3.3 Populasi dan Sampel](#33-populasi-dan-sampel)

[3.4 Variabel Penelitian dan Definisi Operasional](#34-variabel-penelitian-dan-definisi-operasional)

[3.5 Hipotesis Statistik](#35-hipotesis-statistik)

[3.6 Data dan Sumber Data](#36-data-dan-sumber-data)

[3.7 Teknik Pengumpulan Data](#37-teknik-pengumpulan-data)

[3.8 Teknik Keabsahan Data](#38-teknik-keabsahan-data)

[3.9 Teknik Analisis Data](#39-teknik-analisis-data)

[3.10 Etika Penelitian](#310-etika-penelitian)

[DAFTAR PUSTAKA](#daftar-pustaka)

[**Lampiran 1\. Surat Keputusan Dosen Pembimbing Skripsi 27**](#heading=)

[**Lampiran 2\. Contoh Instrumen Penelitian 28**](#heading=)

# **DAFTAR TABEL**

[Tabel 1.1 Penelitian Terdahulu yang Mendasari](#tabel-11-penelitian-terdahulu-yang-mendasari)  
[Tabel 3.1 Timeline Rencana Penelitian](#tabel-31-timeline-rencana-penelitian)  
[Tabel 3.2 Definisi Operasional Variabel](#tabel-32-definisi-operasional-variabel)  
[Tabel 3.3 Indikator, Instrumen, Skala, dan Sumber Data](#tabel-33-indikator-instrumen-skala-dan-sumber-data)  
[Tabel 3.4 Jenis dan Sumber Data](#tabel-34-jenis-dan-sumber-data)  
[Tabel 3.5 Matriks Keselarasan Rumusan Masalah, Data, dan Analisis](#tabel-35-matriks-keselarasan-rumusan-masalah-data-dan-analisis)  
[Tabel 3.6 Klasifikasi Hambatan Pembayaran QRIS](#tabel-36-klasifikasi-hambatan-pembayaran-qris)  
[Tabel 3.7 Kisi-kisi Instrumen System Usability Scale](#tabel-37-kisi-kisi-instrumen-system-usability-scale)  
[Tabel 3.8 Pedoman Interpretasi Skor SUS](#tabel-38-pedoman-interpretasi-skor-sus)  
[Tabel 3.9 Rencana Analisis Data](#tabel-39-rencana-analisis-data)

# **DAFTAR GAMBAR**

[Gambar 3.1 Prosedur Penelitian](#gambar-31-prosedur-penelitian)  
[Gambar 3.2 Alur Pengukuran Durasi dan Jumlah Langkah Transaksi](#gambar-32-alur-pengukuran-durasi-dan-jumlah-langkah-transaksi)

1. # **PENDAHULUAN** {#pendahuluan}

Penelitian ini berangkat dari permasalahan bahwa proses pembayaran QRIS pada UMKM dapat dievaluasi untuk memastikan transaksi berjalan cepat, mudah dipahami, dan minim hambatan. Efisiensi diukur melalui durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami pengguna, sedangkan usability dinilai menggunakan System Usability Scale (SUS). Melalui observasi, usability testing, kuesioner, dan wawancara, penelitian ini diharapkan dapat menghasilkan rekomendasi perbaikan proses pembayaran QRIS pada UMKM.

1. ## **Latar Belakang** {#latar-belakang}

Di era ekonomi digital saat ini, Indonesia mengalami percepatan transformasi sistem pembayaran yang sangat signifikan, didorong oleh kebijakan strategis Bank Indonesia melalui standardisasi QRIS (Quick Response Code Indonesian Standard). Sebagai pilar utama perekonomian nasional, sektor UMKM memegang peranan krusial dalam keberhasilan adaptasi teknologi ini. Namun, efektivitas QRIS tidak cukup hanya diukur dari angka adopsi atau ketersediaan infrastruktur semata; melainkan sejauh mana teknologi tersebut terintegrasi secara mulus dan efisien dalam operasional bisnis sehari-hari di lapangan.

Meskipun tingkat adopsi QRIS meningkat pesat, terdapat diskrepansi antara ekspektasi efisiensi teknologi dengan realitas operasional di lapangan. Fenomena di lapangan menunjukkan bahwa alur transaksi sering kali terhambat oleh berbagai faktor teknis dan perilaku, seperti keterbatasan konektivitas, kompleksitas antarmuka aplikasi, serta perbedaan karakteristik antara QRIS statis dan dinamis. Hambatan-hambatan kecil pada titik transaksi ini, jika terakumulasi, berpotensi menurunkan throughput (kecepatan pemrosesan) transaksi dan menciptakan gesekan (friction) yang merugikan baik bagi pelaku usaha maupun pelanggan.

Studi-studi terdahulu mengenai QRIS cenderung berfokus pada perilaku adopsi, tingkat kepercayaan, dan persepsi kemudahan pengguna menggunakan kuesioner berbasis survei persepsional. Terdapat celah (research gap) yang nyata dalam literatur saat ini, yakni keterbatasan evaluasi yang bersifat empiris terhadap proses transaksi itu sendiri. Sebagian besar penelitian luput dalam mengintegrasikan pengukuran objektif terhadap efisiensi alur transaksi (seperti durasi transaksi, tingkat keberhasilan, dan langkah-langkah prosedural) dengan evaluasi usability yang terstandarisasi. Penelitian yang menitikberatkan pada interaksi real-time di lingkungan ritel yang dinamis masih sangat jarang ditemukan.

Penelitian ini hadir untuk mengisi kekosongan tersebut dengan menggeser fokus dari sekadar "persepsi" kemudahan menjadi "pengukuran" usability yang empiris. Melalui pendekatan kombinasi antara System Usability Scale (SUS)—instrumen standar untuk mengukur sentimen pengguna—dengan observasi teknis terhadap alur kerja transaksi, penelitian ini bertujuan menyediakan kerangka diagnostik yang presisi. Pendekatan ini sangat krusial, karena hasil evaluasi yang dihasilkan dapat menjadi umpan balik (feedback loop) strategis bagi merchant, penyedia layanan sistem pembayaran, hingga pembuat kebijakan dalam melakukan optimalisasi antarmuka dan prosedur QRIS, demi menciptakan ekosistem pembayaran digital yang lebih efisien dan ramah pengguna bagi sektor UMKM di Indonesia.

Penelitian ini menganalisis efisiensi dan usability pembayaran QRIS pada UMKM. Efisiensi diukur melalui durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami pengguna, sedangkan usability dinilai menggunakan System Usability Scale (SUS) (Brooke, 1996; Sauro & Lewis, 2016). Temuan penelitian ini diharapkan dapat menjadi dasar rekomendasi perbaikan proses penerimaan pembayaran QRIS pada UMKM.

2. ## **Batasan Masalah** {#batasan-masalah}

Penelitian ini dibatasi pada evaluasi efisiensi dan usability pembayaran QRIS pada UMKM. Ruang lingkup penelitian mencakup:

1. Objek penelitian adalah UMKM yang menggunakan QRIS Merchant Presented Mode (MPM), baik QRIS statis maupun dinamis.  
   2. Subjek penelitian adalah pelanggan dan kasir atau pemilik UMKM yang terlibat dalam proses pembayaran.  
   3. Efisiensi diukur melalui durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan proses.  
   4. Usability diukur menggunakan System Usability Scale (SUS) terhadap pelanggan dan kasir.  
   5. Penelitian tidak mengumpulkan nominal transaksi per pelanggan, identitas pelanggan, nomor referensi transaksi, maupun data rekening UMKM.  
   6. Temuan penelitian ini tidak digeneralisasikan kepada seluruh UMKM di Indonesia, melainkan terbatas pada UMKM yang menjadi objek penelitian.

   3. ## **Rumusan Masalah** {#rumusan-masalah}

Penerapan pembayaran QRIS pada UMKM belum sepenuhnya diketahui tingkat efisiensi dan usability-nya berdasarkan pengalaman nyata pelanggan maupun kasir. Efisiensi pembayaran QRIS perlu dievaluasi melalui durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami selama proses pembayaran. Di samping hal tersebut, usability pembayaran QRIS juga perlu dinilai untuk memahami sejauh mana pelanggan dan kasir merasa pembayaran QRIS mudah dipahami, jelas, aman, dan nyaman digunakan.

Mengacu pada permasalahan tersebut, penelitian ini dilakukan untuk menganalisis efisiensi dan usability pembayaran QRIS pada UMKM serta mengidentifikasi hambatan yang dapat memengaruhi kelancaran proses pembayaran. Untuk menjawab permasalahan yang telah dirumuskan tersebut, maka diformulasikan beberapa pertanyaan penelitian sebagai berikut:

1. Bagaimana tingkat efisiensi pembayaran QRIS pada UMKM ditinjau dari durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan?  
   2. Bagaimana tingkat usability pembayaran QRIS pada UMKM ditinjau dari persepsi pelanggan dan kasir?  
   3. Apakah terdapat perbedaan efisiensi pembayaran QRIS antara QRIS statis dan QRIS dinamis pada UMKM?  
   4. Rekomendasi perbaikan apa yang dapat diberikan untuk meningkatkan efisiensi dan usability pembayaran QRIS pada UMKM?

   4. ## **Tujuan Penelitian** {#tujuan-penelitian}

Tujuan penelitian ini adalah untuk menganalisis efisiensi dan usability pembayaran QRIS pada UMKM serta merumuskan rekomendasi perbaikan proses penerimaan pembayaran QRIS. Secara lebih rinci, tujuan penelitian dijabarkan sebagai berikut:

1. Menganalisis efisiensi pembayaran QRIS pada UMKM berdasarkan durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami selama proses pembayaran berlangsung.  
   2. Menganalisis usability pembayaran QRIS pada UMKM menggunakan System Usability Scale (SUS) untuk memahami persepsi pelanggan dan kasir mengenai kemudahan, kejelasan informasi, serta kenyamanan penggunaan QRIS.  
   3. Membandingkan efisiensi pembayaran antara QRIS statis dan QRIS dinamis pada UMKM berdasarkan durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami.  
   4. Mengidentifikasi hambatan teknis dan non-teknis yang terjadi selama proses pembayaran QRIS pada UMKM.  
   5. Merumuskan rekomendasi perbaikan proses penerimaan pembayaran QRIS pada UMKM, termasuk rekomendasi terkait jenis QRIS, prosedur layanan kasir, dan kebutuhan pelatihan pengguna.

   5. ## **Manfaat Penelitian** {#manfaat-penelitian}

Manfaat penelitian ini diharapkan dapat memberikan kontribusi bagi pengembangan kajian usability pada sistem pembayaran digital serta membantu UMKM meningkatkan efisiensi dan kualitas proses penerimaan pembayaran QRIS. Hasil penelitian diharapkan dapat digunakan sebagai bahan evaluasi proses pembayaran, identifikasi hambatan, dan penyusunan rekomendasi perbaikan bagi pemilik UMKM maupun kasir.

1. ### **Manfaat Teoretis**

   ### Penelitian ini diharapkan memberikan kontribusi terhadap pengembangan kajian usability pada sistem pembayaran digital, khususnya penerapan SUS dan pengukuran efisiensi proses pada konteks UMKM. Penggunaan SUS sebagai instrumen evaluasi usability telah banyak diterapkan pada berbagai sistem interaksi manusia-komputer (Brooke, 1996; Sauro & Lewis, 2016).
   2. ### **Manfaat Praktis**

   Bagi pemilik UMKM, temuan penelitian ini dapat menjadi bahan evaluasi untuk meningkatkan kelancaran penerimaan pembayaran QRIS. Bagi kasir, temuan penelitian ini dapat digunakan sebagai masukan dalam penyusunan prosedur layanan pembayaran yang lebih jelas dan efisien. Bagi peneliti berikutnya, penelitian ini dapat menjadi referensi untuk pengembangan studi usability pada sistem pembayaran digital.

   6. ## **Kebaruan Penelitian** {#kebaruan-penelitian}

Kebaruan penelitian ini terletak pada konteks, metode, variabel, data, dan integrasi yang digunakan untuk mengevaluasi pembayaran QRIS pada UMKM. Merujuk pada penelusuran literatur yang dilakukan, penelitian terdahulu mengenai QRIS umumnya menilai efektivitas atau persepsi penggunaan QRIS secara umum pada UMKM. Atas dasar tersebut, penelitian ini menerapkan evaluasi efisiensi dan usability secara spesifik pada proses pembayaran QRIS yang terjadi langsung pada titik penjualan UMKM, sehingga konteks penelitiannya lebih operasional dan kontekstual.

Tabel 1.1 Penelitian Terdahulu yang Mendasari

| No. | Peneliti                                     | Metode Penelitian                                                                                                                   | Variabel Penelitian                                                                                          | Hasil Penelitian                                                                                                                                                                                      | Keterbatasan/Gap                                                                                                                                                      |
| :-- | :------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1\. | Puriati, Sugiartana, dan Mertaningrum (2023) | Penelitian kualitatif menggunakan observasi, wawancara, dan dokumentasi pada UMKM di Kabupaten Karangasem.                          | Peran QRIS, kendala penerapan QRIS, dan efektivitas penerapan QRIS.                                          | QRIS berdampak positif bagi UMKM karena memberikan kemudahan, efisiensi, dan transparansi pelaporan penjualan. Kendala utama meliputi pemahaman masyarakat dan jaringan internet yang kurang memadai. | Penelitian belum menggunakan usability testing maupun instrumen usability terstandar seperti SUS; efisiensi belum diukur melalui durasi dan jumlah langkah transaksi. |
| 2\. | Kusnandar, Sari, dan Sahroni (2024)          | Penelitian kuantitatif menggunakan kuesioner dan analisis regresi pada UMKM di Kota Tasikmalaya.                                    | Persepsi manfaat, kemudahan penggunaan, dan efisiensi pembayaran digital.                                    | Persepsi manfaat dan kemudahan penggunaan QRIS berpengaruh terhadap efisiensi pembayaran digital pada UMKM.                                                                                           | Efisiensi diukur melalui persepsi responden, bukan durasi transaksi, jumlah langkah, tingkat keberhasilan, maupun hambatan aktual.                                    |
| 3\. | Yulia, Syamsidar, dan Rusnaidi (2026)        | Penelitian kuantitatif menggunakan kuesioner dan analisis regresi pada UMKM sektor kuliner di Kecamatan Kuta Alam, Kota Banda Aceh. | Efektivitas penggunaan QRIS, kemudahan penggunaan, keamanan, kecepatan, dampak usaha, dan kepuasan pengguna. | QRIS dinilai efektif sebagai alat transaksi UMKM karena mudah digunakan, cepat, aman, dan memberikan dampak positif terhadap usaha.                                                                   | Penelitian menilai efektivitas berdasarkan persepsi responden dan belum mengevaluasi proses pembayaran QRIS secara langsung melalui usability testing.                |

1. ### **Sintesis Kebaruan** {#sintesis-kebaruan}

Berdasarkan penelusuran literatur yang dilakukan, penelitian terdahulu mengenai QRIS pada UMKM umumnya menilai efektivitas melalui persepsi responden menggunakan kuesioner dan analisis regresi. Puriati, Sugiartana, dan Mertaningrum (2023) menilai penerapan QRIS melalui observasi, wawancara, dan dokumentasi, tetapi belum menggunakan usability testing maupun instrumen usability terstandar. Kusnandar, Sari, dan Sahroni (2024) mengukur efisiensi pembayaran digital melalui persepsi manfaat dan kemudahan penggunaan QRIS, bukan melalui durasi transaksi, jumlah langkah, maupun hambatan yang dialami secara langsung.

Yulia, Syamsidar, dan Rusnaidi (2026) menilai efektivitas penggunaan QRIS berdasarkan persepsi kemudahan, keamanan, kecepatan, dan kepuasan pengguna. Namun, penelitian tersebut belum mengevaluasi proses pembayaran QRIS secara langsung melalui usability testing dan pengukuran efisiensi transaksi. Berdasarkan penelitian terdahulu yang ditinjau, masih terbatas penelitian yang secara khusus mengintegrasikan observasi proses pembayaran, pengukuran efisiensi transaksi, dan usability testing menggunakan SUS pada konteks pembayaran QRIS di UMKM.

Atas dasar tersebut, penelitian ini berfokus pada analisis efisiensi dan usability pembayaran QRIS pada UMKM melalui observasi terstruktur, usability testing, kuesioner SUS, dan wawancara semi-terstruktur. Temuan penelitian ini diharapkan dapat memberikan rekomendasi perbaikan proses pembayaran QRIS pada UMKM.

2. # **KAJIAN PUSTAKA** {#kajian-pustaka}
   1. ## **Tinjauan Pustaka** {#tinjauan-pustaka}

Penelitian mengenai QRIS pada UMKM umumnya berfokus pada efektivitas penggunaan, persepsi kemudahan, keamanan, kecepatan, dan dampak terhadap kinerja usaha. Puriati, Sugiartana, dan Mertaningrum (2023) menunjukkan bahwa penerapan QRIS pada UMKM memberikan dampak positif berupa kemudahan, efisiensi, dan transparansi pelaporan penjualan. Di samping hal tersebut, Yulia, Syamsidar, dan Rusnaidi (2026) menemukan bahwa QRIS dinilai efektif sebagai alat transaksi UMKM karena mudah digunakan, cepat, aman, dan memberikan dampak positif terhadap usaha.

Kusnandar, Sari, dan Sahroni (2024) juga menunjukkan bahwa persepsi manfaat dan kemudahan penggunaan QRIS berpengaruh pada efisiensi pembayaran digital pada UMKM. Temuan tersebut mengindikasikan bahwa QRIS dianggap bermanfaat karena mempercepat transaksi, meningkatkan keamanan, dan mempermudah pencatatan keuangan UMKM (Kusnandar et al., 2024; Puriati et al., 2023; Yulia et al., 2026).

Namun, sebagian besar penelitian menggunakan pendekatan survei berbasis persepsi dan belum mengevaluasi alur transaksi secara langsung. Kusnandar et al. (2024) mengukur efisiensi melalui persepsi manfaat dan kemudahan penggunaan, sedangkan Yulia et al. (2026) menilai efektivitas QRIS berdasarkan persepsi kemudahan, keamanan, kecepatan, dan kepuasan pengguna. Padahal, usability tidak hanya berkaitan dengan persepsi pengguna, tetapi juga dengan kemampuan pengguna menyelesaikan tujuan secara efektif dan efisien dalam konteks penggunaan tertentu (International Organization for Standardization \[ISO\], 2018). Atas dasar tersebut, evaluasi proses pembayaran QRIS perlu dilakukan melalui observasi langsung dan pengukuran perilaku pengguna.

2. ## **Landasan Teoretik** {#landasan-teoretik}
   1. ### _**Sistem Informasi**_

Sistem informasi merupakan kombinasi antara manusia, proses, data, teknologi, dan konteks organisasi untuk mendukung aktivitas serta pengambilan keputusan. Dalam konteks UMKM, sistem pembayaran QRIS merupakan bagian dari sistem informasi yang menghubungkan pelanggan, kasir, aplikasi pembayaran, dan proses pencatatan transaksi (Laudon & Laudon, 2022).

2. ### **QRIS**

QRIS adalah standar kode QR nasional yang memfasilitasi pembayaran digital antara pelanggan dan merchant di Indonesia. Pada QRIS Merchant Presented Mode, merchant menampilkan kode QR dan pelanggan memindainya menggunakan aplikasi pembayaran untuk menyelesaikan transaksi (ASPI, 2026; BRI, 2024).

QRIS statis memerlukan pelanggan memasukkan nilai transaksi secara manual setelah memindai kode QR. Sebaliknya, QRIS dinamis dibuat oleh merchant dengan nominal tertentu sehingga pelanggan hanya perlu mengonfirmasi dan mengotorisasi pembayaran (BRI, 2024).

3. ### **Usability**

Usability adalah sejauh mana suatu produk dapat digunakan oleh pengguna tertentu untuk mencapai tujuan tertentu dengan effectiveness, efficiency, dan satisfaction dalam konteks penggunaan tertentu (ISO, 2018). Effectiveness mengacu pada akurasi dan kelengkapan pencapaian tujuan, efficiency mengacu pada sumber daya yang digunakan, sedangkan satisfaction mengacu pada kenyamanan dan penerimaan pengguna (ISO, 2018).

4. ### **System Usability Scale**

System Usability Scale (SUS) adalah instrumen usability yang terdiri atas sepuluh pernyataan dengan skala Likert 1–5. Hasil pengisian SUS diolah menjadi skor akhir dalam rentang 0–100, di mana skor yang lebih tinggi menunjukkan persepsi usability yang lebih baik (Brooke, 1996).

Skor SUS 68 umumnya digunakan sebagai rata-rata acuan lintas studi, sedangkan skor di atas 80 dikategorikan sebagai excellent (Sauro & Lewis, 2016). Atas dasar tersebut, SUS digunakan pada studi yang dilakukan untuk menilai persepsi usability pelanggan dan kasir terhadap pembayaran QRIS.

5. ### **Efisiensi Proses** {#efisiensi-proses}

Efisiensi proses mengacu pada kemampuan sistem membantu pengguna mencapai tujuan dengan penggunaan sumber daya yang minimal, termasuk waktu, usaha, dan langkah interaksi (ISO, 2018). Pada studi yang dilakukan, efisiensi diukur melalui durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan yang dialami pelanggan maupun kasir.

3. ## **Kerangka Berpikir**

Penelitian ini berangkat dari permasalahan bahwa efisiensi dan usability pembayaran QRIS pada UMKM belum diketahui secara nyata. Data diperoleh melalui observasi transaksi, usability testing, kuesioner SUS, dan wawancara kasir atau pemilik UMKM.

Efisiensi dipengaruhi oleh jenis QRIS, jumlah langkah, dan hambatan teknis. Usability dipengaruhi oleh kemudahan penggunaan, kejelasan informasi, dan kepercayaan pengguna. Hasil analisis digunakan untuk mengidentifikasi hambatan serta merumuskan rekomendasi perbaikan proses pembayaran QRIS pada UMKM.

1. ### **Kerangka berpikir dapat memuat**

Efisiensi dan usability pembayaran QRIS pada UMKM perlu dievaluasi untuk memastikan proses transaksi berjalan cepat, mudah dipahami, dan minim hambatan. Efisiensi dipengaruhi oleh jenis QRIS, jumlah langkah transaksi, dan hambatan teknis, sedangkan usability dipengaruhi oleh kemudahan penggunaan, kejelasan informasi, dan kepercayaan pengguna. Kedua aspek tersebut dievaluasi melalui observasi terstruktur, usability testing, kuesioner System Usability Scale (SUS), dan wawancara.

Jenis QRIS (X1​), jumlah langkah transaksi (X2​), dan hambatan teknis (X3​) diduga memengaruhi efisiensi pembayaran QRIS (Y2​). Kemudahan penggunaan (X4​), kejelasan informasi (X5​), dan kepercayaan pengguna (X6​) diduga memengaruhi usability pembayaran QRIS (Y1​).

Hasil analisis efisiensi dan usability digunakan untuk mengidentifikasi hambatan pembayaran QRIS pada UMKM serta merumuskan rekomendasi perbaikan proses penerimaan pembayaran QRIS.  
![][image2]

Efisiensi pembayaran QRIS dinilai melalui durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan. Usability pembayaran QRIS dinilai melalui persepsi kemudahan penggunaan, kejelasan informasi, dan kepercayaan pengguna menggunakan kuesioner SUS. Hasil analisis keduanya digunakan untuk mengidentifikasi hambatan serta merumuskan rekomendasi perbaikan proses pembayaran QRIS pada UMKM.

4. ## **Pengembangan Hipotesis (Bila Ada)**

Hipotesis teoretis berisi **dugaan atau jawaban sementara terhadap rumusan masalah yang dibangun berdasarkan teori dan/atau hasil penelitian terdahulu**.  
Hipotesis digunakan terutama pada penelitian yang menguji **hubungan, pengaruh, perbedaan, atau keterkaitan antarvariabel**. Tidak semua penelitian Sistem Informasi memerlukan hipotesis.  
Penelitian yang bersifat pengembangan sistem, perancangan aplikasi, atau eksplorasi tertentu **dapat tidak menggunakan hipotesis** apabila tujuan penelitian tidak mengharuskan pengujian hubungan atau pengaruh antarvariabel.

### **Contoh**

Jika penelitian menguji pengaruh _Perceived Usefulness_ (X₁) dan _Perceived Ease of Use_ (X₂) terhadap _Behavioral Intention_ (Y), hipotesis dapat dirumuskan:  
**H₁:** _Perceived Usefulness_ berpengaruh terhadap _Behavioral Intention_ pengguna sistem.  
**H₂:** _Perceived Ease of Use_ berpengaruh terhadap _Behavioral Intention_ pengguna sistem.  
Hipotesis harus dibangun berdasarkan **landasan teori dan hasil penelitian terdahulu**, bukan sekadar dugaan peneliti.

3. # **METODE PENELITIAN** {#metode-penelitian}

## **3.1 Pendekatan, Jenis, dan Prosedur Penelitian**

### **3.1.1 Pendekatan Penelitian**

Penelitian ini menggunakan pendekatan campuran (_mixed methods_) dengan desain _explanatory sequential_. Pendekatan kuantitatif digunakan untuk menjawab pertanyaan penelitian mengenai tingkat efisiensi pembayaran QRIS, tingkat usability berdasarkan skor _System Usability Scale_ (SUS), serta perbedaan efisiensi antara QRIS statis dan QRIS dinamis. Pendekatan kualitatif digunakan untuk menjelaskan alasan di balik pola kuantitatif tersebut, terutama hambatan teknis dan non-teknis yang dialami pelanggan maupun kasir, serta persepsi pengguna terhadap kejelasan, kemudahan, dan kepercayaan dalam proses pembayaran. Integrasi kedua jenis data dilakukan pada tahap interpretasi melalui _joint display_, yaitu tabel yang mempertemukan temuan kuantitatif dengan penjelasan kualitatif untuk menghasilkan interpretasi dan rekomendasi yang utuh (Creswell & Plano Clark, 2018; Fetters et al., 2013).

Desain _explanatory sequential_ dipilih karena data kuantitatif dikumpulkan dan dianalisis terlebih dahulu, kemudian data kualitatif dikumpulkan untuk menjelaskan hasil tersebut. Urutan ini sesuai dengan tujuan penelitian yang menempatkan pengukuran efisiensi dan usability sebagai fokus utama, sementara wawancara berfungsi memperdalam pemahaman terhadap pengalaman pengguna. Maka dari itu, penelitian ini tidak sekadar menggabungkan kuesioner dan wawancara, tetapi menetapkan secara eksplisit bagaimana kedua data saling melengkapi pada tahap analisis dan penarikan kesimpulan.

### **3.1.2 Jenis dan Desain Penelitian**

Berdasarkan tujuannya, penelitian ini merupakan penelitian evaluatif deskriptif dengan studi lapangan (_field study_). Penelitian evaluatif dipilih karena objek yang dikaji adalah proses pembayaran QRIS yang sudah berjalan di UMKM, bukan sistem baru yang dikembangkan oleh peneliti. Penelitian deskriptif digunakan untuk menggambarkan durasi transaksi, jumlah langkah, tingkat keberhasilan, hambatan, dan skor SUS secara sistematis. Studi lapangan dipilih agar pengukuran dilakukan pada konteks penggunaan nyata, yaitu di meja kasir atau area pembayaran UMKM, sehingga perilaku yang diamati mencerminkan kondisi aktual, bukan simulasi laboratorium.

Penelitian ini tidak dirancang sebagai eksperimen karena peneliti tidak memanipulasi jenis QRIS, nominal transaksi, atau perlakuan pengguna. Jenis QRIS yang digunakan merupakan kondisi yang telah ditentukan oleh masing-masing UMKM. Komponen perbandingan antara QRIS statis dan QRIS dinamis bersifat komparatif, bukan kausal, sehingga perbedaan yang ditemukan tidak dapat secara langsung diatribusikan hanya kepada jenis QRIS tanpa mempertimbangkan karakteristik UMKM, pengalaman kasir, dan kondisi teknis pada saat observasi. Keterbatasan ini dijelaskan pada bagian analisis dan pembahasan.

Usability testing pada studi yang dilakukan bersifat formatif, yaitu evaluasi yang bertujuan menemukan masalah dan merumuskan perbaikan, bukan evaluasi sumatif untuk memberi peringkat akhir suatu produk. Pengujian dilakukan berbasis tugas (_task-based testing_) pada transaksi nyata dengan campur tangan moderator yang dibatasi sekecil mungkin. Pendekatan ini sejalan dengan praktik usability testing yang menekankan pengamatan perilaku pengguna saat menyelesaikan tugas dalam konteks yang mendekati penggunaan sesungguhnya (Nielsen, 1994; Rubin & Chisnell, 2008; Tullis & Albert, 2013).

### **3.1.3 Prosedur Penelitian**

Prosedur penelitian disusun dalam sembilan tahap yang saling terkait. Tahap pertama adalah studi pendahuluan dan kajian literatur untuk memantapkan kerangka konseptual, definisi operasional, dan indikator pengukuran. Tahap kedua adalah penyusunan instrumen, yang meliputi protokol observasi transaksi, lembar pencatatan langkah dan hambatan, kuesioner SUS berbahasa Indonesia, pedoman wawancara semi-terstruktur, serta formulir persetujuan partisipan. Tahap ketiga adalah uji coba instrumen pada sejumlah kecil transaksi dan partisipan untuk memeriksa kejelasan instruksi, kelayakan waktu pengamatan, dan konsistensi kategori pengamatan. Tahap keempat adalah penentuan UMKM dan partisipan berdasarkan kriteria purposif yang telah ditetapkan.

Tahap kelima adalah pengumpulan data kuantitatif melalui observasi transaksi QRIS statis dan dinamis serta pemberian kuesioner SUS kepada pelanggan dan kasir setelah transaksi selesai. Tahap keenam adalah analisis awal data kuantitatif untuk memperoleh gambaran deskriptif dan mengidentifikasi kasus ekstrem atau pola yang memerlukan penjelasan. Tahap ketujuh adalah pengumpulan data kualitatif melalui wawancara semi-terstruktur dengan informan yang dipilih secara purposif, dengan fokus pada pengalaman, hambatan, dan saran perbaikan. Tahap kedelapan adalah analisis kualitatif dan integrasi temuan kuantitatif dan kualitatif. Tahap kesembilan adalah perumusan rekomendasi dan penyusunan laporan. Alur prosedur penelitian disajikan pada Gambar 3.1.

![Gambar 3.1 Prosedur Penelitian](figures/gambar-3.1-prosedur-penelitian.png)

**Gambar 3.1 Prosedur Penelitian**

Rincian kegiatan dan luaran setiap tahap disajikan pada Tabel 3.1. Jadwal yang tercantum merupakan rencana relatif dan akan disesuaikan dengan izin lokasi, ketersediaan partisipan, serta kalender akademik. Tanggal pelaksanaan akhir ditandai sebagai informasi yang masih perlu dikonfirmasi.

**Tabel 3.1 Timeline Rencana Penelitian**

| Tahap | Kegiatan                               | Luaran                                                                     | Perkiraan Waktu |
| :---- | :------------------------------------- | :------------------------------------------------------------------------- | :-------------- |
| 1     | Studi pendahuluan dan kajian literatur | Kerangka konseptual, definisi operasional, dan indikator                   | Minggu 1–2      |
| 2     | Penyusunan instrumen penelitian        | Protokol observasi, kuesioner SUS, pedoman wawancara, formulir persetujuan | Minggu 2–3      |
| 3     | Uji coba instrumen dan perbaikan       | Instrumen final dan catatan perbaikan                                      | Minggu 3–4      |
| 4     | Penentuan UMKM dan partisipan          | Daftar UMKM dan partisipan yang memenuhi kriteria                          | Minggu 4        |
| 5     | Pengumpulan data kuantitatif           | Data durasi, langkah, keberhasilan, hambatan, dan skor SUS                 | Minggu 4–6      |
| 6     | Analisis awal data kuantitatif         | Statistik deskriptif dan daftar kasus yang perlu dijelaskan                | Minggu 6–7      |
| 7     | Pengumpulan data kualitatif            | Transkrip wawancara dan catatan lapangan                                   | Minggu 7–8      |
| 8     | Analisis kualitatif dan integrasi      | Tema, _joint display_, dan interpretasi                                    | Minggu 8–9      |
| 9     | Perumusan rekomendasi dan pelaporan    | Rekomendasi dan draf laporan                                               | Minggu 9–10     |

Sumber: Rencana penelitian (2026)

### **3.1.4 Prosedur Usability Testing dan Pengamatan Transaksi**

Usability testing dilaksanakan pada transaksi pembayaran yang benar-benar terjadi di UMKM. Partisipan tidak diminta melakukan transaksi fiktif dengan nominal yang direkayasa, tetapi menyelesaikan pembayaran atas pembelian yang memang dilakukan. Peneliti berperan sebagai pengamat pasif dan hanya memberikan bantuan apabila partisipan mengalami kebuntuan yang berpotensi mengganggu antrean atau merugikan pihak lain. Setiap bantuan yang diberikan dicatat sebagai bagian dari hambatan dan menyebabkan transaksi diklasifikasikan sebagai berhasil dengan bantuan, bukan berhasil mandiri.

Setiap sesi pengamatan menggunakan skenario tugas yang sama untuk kedua jenis QRIS, yaitu pelanggan menyelesaikan pembayaran melalui aplikasi pembayaran yang dipilih sendiri, kemudian kasir memverifikasi bahwa pembayaran telah diterima. Pada QRIS statis, pelanggan harus memasukkan nominal secara manual setelah memindai kode. Pada QRIS dinamis, nominal telah ditetapkan oleh merchant sehingga pelanggan hanya perlu memeriksa nominal, memilih metode pembayaran, dan mengotorisasi transaksi. Perbedaan langkah inilah yang menjadi dasar pengukuran jumlah langkah dan durasi transaksi.

Pengamatan dilakukan dengan dua pengamat pada sebagian sesi untuk memeriksa konsistensi pencatatan. Pengamat pertama mencatat waktu dan urutan langkah, sedangkan pengamat kedua mencatat kategori hambatan dan kejadian khusus. Perekaman layar atau video diarahkan pada area transaksi dan perangkat, bukan pada wajah atau identitas pelanggan. Apabila perekaman tidak memungkinkan karena kebijakan lokasi, pengukuran dilakukan dengan _stopwatch_ dan lembar observasi tercetak.

### **3.1.5 Prosedur Perbandingan QRIS Statis dan QRIS Dinamis**

Perbandingan dilakukan dengan membandingkan transaksi yang menggunakan QRIS statis dan transaksi yang menggunakan QRIS dinamis pada UMKM yang memenuhi kriteria. Unit perbandingan adalah transaksi, bukan partisipan, karena pertanyaan penelitian ketiga berkaitan dengan efisiensi proses pembayaran. Setiap transaksi dicatat sebagai satu observasi dengan atribut jenis QRIS, durasi, jumlah langkah, status keberhasilan, dan kategori hambatan.

Apabila suatu UMKM menggunakan kedua jenis QRIS dan memungkinkan untuk dilakukan pencocokan transaksi berdasarkan karakteristik tertentu, analisis tambahan dengan pendekatan berpasangan (_paired_) dapat dilakukan. Sebaliknya, apabila transaksi statis dan dinamis berasal dari UMKM yang berbeda, analisis utama menggunakan pendekatan kelompok independen (_independent groups_). Keputusan mengenai pendekatan analisis ditetapkan setelah struktur data akhir diketahui dan dilaporkan secara transparan. Untuk mengurangi potensi faktor perancu, karakteristik UMKM seperti sektor usaha, perkiraan volume transaksi harian, dan pengalaman kasir dicatat sebagai variabel kontekstual, meskipun tidak diuji sebagai variabel bebas.

## **3.2 Lokasi Penelitian**

Penelitian dilaksanakan pada UMKM yang menerima pembayaran QRIS di **[TO BE CONFIRMED]**. Lokasi penelitian belum dapat ditetapkan secara definitif pada tahap proposal karena masih menunggu izin pemilik UMKM dan penyesuaian dengan jadwal operasional. Kriteria pemilihan lokasi adalah sebagai berikut.

1. UMKM telah menggunakan QRIS sebagai metode pembayaran selama minimal tiga bulan.
2. UMKM menggunakan QRIS _Merchant Presented Mode_ (MPM), baik statis maupun dinamis.
3. UMKM memiliki transaksi QRIS yang cukup sering sehingga pengamatan dapat dilakukan dalam waktu yang wajar.
4. Pemilik UMKM memberikan izin tertulis atau lisan untuk pelaksanaan observasi, wawancara, dan dokumentasi.
5. Lokasi dapat dijangkau peneliti dan memungkinkan pengamatan tanpa mengganggu proses pelayanan.

Alasan pemilihan UMKM sebagai lokasi penelitian adalah karena UMKM merupakan kelompok pengguna QRIS yang paling dekat dengan transaksi sehari-hari dan paling merasakan dampak efisiensi pembayaran terhadap antrean, kecepatan layanan, dan pengalaman pelanggan. Sejumlah studi menunjukkan bahwa adopsi QRIS pada UMKM dipengaruhi oleh persepsi kemudahan, manfaat, serta hambatan teknis dan non-teknis (Setiawan & Mahyuni, 2020; Yuliati & Handayani, 2021). Di samping hal tersebut, UMKM memiliki variasi jenis QRIS yang memungkinkan perbandingan statis dan dinamis dilakukan dalam konteks yang relatif serupa.

Ruang lingkup lokasi dibatasi pada area pembayaran di dalam atau di sekitar tempat usaha, termasuk meja kasir, area swalayan, dan area pengambilan pesanan. Penelitian tidak mencakup transaksi daring yang tidak melibatkan interaksi tatap muka antara pelanggan dan kasir. Periode penelitian direncanakan pada **[TO BE CONFIRMED]** dan akan disesuaikan dengan jam operasional UMKM, misalnya pada jam sibuk dan jam sepi untuk memperoleh variasi kondisi transaksi.

## **3.3 Populasi dan Sampel**

### **3.3.1 Populasi**

Populasi penelitian ini terdiri atas dua tingkat. Pertama, populasi transaksi, yaitu seluruh transaksi pembayaran QRIS yang terjadi pada UMKM yang memenuhi kriteria lokasi penelitian selama periode pengamatan. Kedua, populasi pengguna, yaitu seluruh pelanggan yang melakukan pembayaran QRIS dan seluruh kasir atau pemilik UMKM yang mengoperasikan QRIS di lokasi tersebut. Populasi transaksi digunakan untuk menjawab pertanyaan penelitian tentang efisiensi, sedangkan populasi pengguna digunakan untuk menjawab pertanyaan penelitian tentang usability melalui SUS dan wawancara.

Karena tidak tersedia kerangka sampel (_sampling frame_) yang lengkap dan mutakhir, penelitian ini tidak menggunakan sampel acak probabilistik. Populasi penelitian bersifat terbatas pada UMKM yang bersedia dan memenuhi kriteria, sehingga temuan penelitian ini tidak dapat digeneralisasikan kepada seluruh UMKM di Indonesia. Generalisasi yang dimungkinkan adalah generalisasi analitis terhadap konsep efisiensi dan usability pembayaran QRIS, bukan generalisasi statistik terhadap populasi nasional.

### **3.3.2 Unit Analisis dan Unit Observasi**

Unit analisis penelitian ini berbeda sesuai pertanyaan penelitian. Untuk pertanyaan penelitian tentang efisiensi dan perbandingan QRIS statis–dinamis, unit analisis adalah satu peristiwa transaksi pembayaran. Untuk pertanyaan penelitian tentang usability, unit analisis adalah individu, yaitu pelanggan atau kasir yang mengisi kuesioner SUS. Untuk pertanyaan penelitian tentang rekomendasi, unit analisis adalah tema atau kategori hambatan yang diidentifikasi dari observasi dan wawancara.

Unit observasi adalah objek yang diamati secara langsung, yaitu proses transaksi di area pembayaran, perilaku pelanggan dan kasir selama transaksi, serta kondisi perangkat dan jaringan yang digunakan. Pemisahan antara unit analisis dan unit observasi penting agar jumlah transaksi tidak disamakan dengan jumlah partisipan. Satu partisipan dapat terlibat dalam beberapa transaksi, dan satu transaksi dapat melibatkan dua partisipan, yaitu pelanggan dan kasir.

### **3.3.3 Teknik Sampling**

Pemilihan UMKM dilakukan secara purposif (_purposive sampling_) berdasarkan kriteria lokasi yang telah ditetapkan. Teknik ini dipilih karena penelitian membutuhkan UMKM yang benar-benar menggunakan QRIS dan dapat diakses selama periode penelitian, bukan sampel acak yang mungkin tidak memenuhi kebutuhan observasi. Untuk memperoleh variasi, UMKM dipilih dengan mempertimbangkan sektor usaha, perkiraan volume transaksi, dan jenis QRIS yang digunakan.

Pengambilan data transaksi dilakukan secara konsekutif (_consecutive sampling_) dalam jendela observasi yang telah ditentukan. Setiap transaksi yang memenuhi kriteria inklusi dicatat sampai jumlah target terpenuhi atau periode observasi berakhir. Teknik ini dipilih karena peneliti tidak dapat mengendalikan siapa yang datang dan bertransaksi pada saat observasi. Untuk mengurangi bias waktu, observasi dilakukan pada beberapa hari dan beberapa jam operasional yang berbeda.

Partisipan SUS dipilih secara purposif-konveniens, yaitu pelanggan dan kasir yang baru saja menyelesaikan transaksi QRIS dan bersedia mengisi kuesioner. Partisipan wawancara dipilih secara purposif dengan variasi maksimum (_maximum variation sampling_) untuk mencakup pelanggan dan kasir, pengguna QRIS statis dan dinamis, serta pengguna dengan pengalaman yang berbeda. Teknik ini bertujuan memperoleh perspektif yang beragam, bukan representasi statistik.

### **3.3.4 Kriteria Inklusi dan Eksklusi**

Kriteria inklusi untuk UMKM adalah: (a) menggunakan QRIS MPM, (b) memiliki transaksi QRIS selama periode observasi, (c) pemilik atau pengelola memberikan izin, dan (d) lokasi dapat diakses tanpa mengganggu operasional. Kriteria eksklusi untuk UMKM adalah: (a) hanya menerima pembayaran tunai atau transfer non-QRIS, (b) sedang mengalami gangguan sistem yang permanen sehingga transaksi tidak dapat berjalan, dan (c) tidak bersedia diobservasi.

Kriteria inklusi untuk transaksi adalah: (a) transaksi dilakukan melalui QRIS statis atau dinamis, (b) pelanggan dan kasir terlibat secara langsung, (c) transaksi memiliki titik awal dan titik akhir yang dapat diamati, dan (d) data durasi serta langkah dapat dicatat secara lengkap. Kriteria eksklusi untuk transaksi adalah: (a) transaksi dibatalkan sebelum upaya pembayaran dimulai, (b) transaksi merupakan uji coba perangkat atau transaksi internal yang tidak melibatkan pelanggan, dan (c) data tidak lengkap karena perangkat mati atau pengamat kehilangan pandangan.

Kriteria inklusi untuk partisipan SUS dan wawancara adalah: (a) berusia minimal 17 tahun, (b) pernah menyelesaikan pembayaran QRIS di UMKM yang diteliti, (c) bersedia memberikan persetujuan, dan (d) dapat berkomunikasi dalam Bahasa Indonesia. Kriteria eksklusi adalah partisipan yang tidak menyelesaikan kuesioner, memberikan jawaban tidak lengkap, atau menarik diri di tengah proses.

### **3.3.5 Ukuran Sampel dan Justifikasi**

Jumlah sampel pada studi yang dilakukan dibedakan menjadi jumlah UMKM, jumlah transaksi, jumlah responden SUS, dan jumlah informan wawancara. Pembedaan ini penting karena masing-masing memiliki dasar pertimbangan metodologis yang berbeda.

Jumlah UMKM ditetapkan secara purposif dengan minimal dua UMKM untuk setiap jenis QRIS, sehingga perbandingan awal antara QRIS statis dan dinamis dapat dilakukan. Jumlah final UMKM adalah **[TO BE CONFIRMED]** dan akan disesuaikan dengan izin serta ketersediaan lokasi. Untuk mengurangi confounding, UMKM diupayakan memiliki karakteristik yang relatif sebanding dalam hal sektor usaha dan kompleksitas layanan.

Jumlah transaksi ditargetkan minimal 30 transaksi per jenis QRIS, sehingga total minimal 60 transaksi. Angka ini digunakan sebagai target operasional agar distribusi rata-rata durasi mendekati normal berdasarkan teorema limit pusat dan agar uji non-parametrik memiliki daya yang memadai untuk mendeteksi perbedaan yang cukup besar (Field, 2018). Perhitungan daya uji _a priori_ untuk uji-t independen dua sisi dengan taraf signifikansi 0,05, daya 0,80, dan _effect size_ sedang (_d_ = 0,50) menghasilkan kebutuhan sekitar 64 transaksi per kelompok (Cohen, 1988). Karena penelitian ini merupakan studi lapangan dengan keterbatasan akses, target 30 transaksi per jenis ditetapkan sebagai batas minimal, sedangkan penambahan hingga 64 transaksi per jenis dilakukan apabila kondisi lapangan memungkinkan. Daya uji dan _effect size_ akan dilaporkan secara transparan apabila jumlah transaksi yang diperoleh berada di bawah perhitungan ideal.

Jumlah responden SUS ditargetkan minimal 20 pelanggan dan 20 kasir atau pengelola UMKM. Dengan asumsi simpangan baku skor SUS sekitar 17 poin, jumlah tersebut memberikan galat baku sekitar 3,8 poin dan interval kepercayaan 95% sekitar ±7,5 poin, sehingga cukup untuk memberikan gambaran rata-rata usability pada tingkat kelompok. Angka ini bukan angka mutlak, tetapi target operasional yang dapat dipertanggungjawabkan untuk penelitian evaluatif berskala kecil. Untuk keperluan evaluasi usability formatif, Hwang dan Salvendy (2010) mengusulkan aturan 10±2, yaitu sekitar 10 hingga 12 partisipan per evaluasi, dengan jumlah yang dapat bervariasi menurut kompleksitas sistem. Atas dasar tersebut, target 20 responden per kelompok pada studi yang dilakukan bersifat konservatif dan disesuaikan dengan kebutuhan analisis SUS, bukan semata-mata mengikuti angka 5 pengguna yang sering dikutip. Apabila memungkinkan, jumlah responden ditambah untuk memperkecil interval kepercayaan.

Jumlah informan wawancara ditargetkan minimal enam orang per kelompok, yaitu pelanggan dan kasir/pengelola, dan dilanjutkan hingga tidak ditemukan tema baru (_data saturation_). Guest et al. (2006) menunjukkan bahwa untuk kelompok yang relatif homogen, sejumlah kecil wawancara dapat mengidentifikasi tema-tema utama, sedangkan tema yang lebih rinci memerlukan jumlah yang lebih besar. Atas dasar tersebut, jumlah informan tidak ditetapkan secara kaku, tetapi dihentikan berdasarkan kriteria kejenuhan data yang didokumentasikan dalam catatan penelitian.

## **3.4 Variabel Penelitian dan Definisi Operasional**

### **3.4.1 Jenis Variabel**

Variabel pada studi yang dilakukan dikelompokkan menjadi variabel kelompok, variabel terikat, dan variabel kontekstual. Variabel kelompok utama adalah jenis QRIS, yaitu QRIS statis dan QRIS dinamis, yang berskala nominal. Variabel terikat pertama adalah efisiensi pembayaran QRIS, yang diukur melalui empat indikator, yaitu durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan. Variabel terikat kedua adalah usability pembayaran QRIS, yang diukur melalui skor SUS. Variabel kontekstual meliputi peran pengguna (pelanggan atau kasir), pengalaman menggunakan QRIS, jenis perangkat, dan karakteristik UMKM. Variabel kontekstual tidak diuji sebagai variabel bebas, tetapi digunakan untuk mendeskripsikan kondisi penelitian dan membantu interpretasi.

Perlu ditegaskan bahwa sepuluh item SUS bukan merupakan sepuluh variabel penelitian yang berdiri sendiri. Item-item tersebut merupakan indikator reflektif dari satu konstruk usability, sehingga analisis utama dilakukan pada skor komposit SUS dalam rentang 0–100. Pemilahan per item hanya digunakan untuk keperluan diagnostik, misalnya mengidentifikasi item yang paling rendah, dan tidak digunakan untuk menguji hipotesis antarvariabel.

### **3.4.2 Definisi Operasional Variabel**

Definisi operasional disusun agar setiap konstruk dapat diamati dan diukur secara konsisten. Tabel 3.2 menyajikan definisi operasional, indikator, cara pengukuran, skala, dan sumber data untuk setiap variabel.

**Tabel 3.2 Definisi Operasional Variabel**

| Variabel/Konstruk          | Definisi Operasional                                                                                                                                       | Indikator                              | Cara Pengukuran                                                                             | Skala             | Sumber Data               |
| :------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------- | :------------------------------------------------------------------------------------------ | :---------------- | :------------------------ |
| Jenis QRIS (X)             | Jenis kode QR yang digunakan pada transaksi, yaitu QRIS statis yang nominalnya dimasukkan pelanggan atau QRIS dinamis yang nominalnya ditetapkan merchant. | Kategori QRIS statis dan QRIS dinamis. | Klasifikasi berdasarkan tampilan kode QR dan alur transaksi; dicatat pada lembar observasi. | Nominal           | Observasi dan dokumentasi |
| Durasi transaksi (Y1a)     | Waktu yang dibutuhkan sejak titik awal pembayaran sampai pembayaran dikonfirmasi berhasil.                                                                 | Lama transaksi dalam detik.            | _Stopwatch_ atau _timestamp_ video; dihitung selisih waktu akhir dan awal.                  | Rasio (detik)     | Observasi                 |
| Jumlah langkah (Y1b)       | Banyaknya tindakan diskret yang dilakukan pelanggan dan kasir dari titik awal sampai pembayaran dikonfirmasi.                                              | Jumlah langkah teramati.               | Penghitungan berdasarkan taksonomi langkah pada bagian 3.7.1.                               | Rasio (cacah)     | Observasi                 |
| Tingkat keberhasilan (Y1c) | Proporsi transaksi yang berhasil diselesaikan dan dikonfirmasi terhadap seluruh transaksi yang diamati.                                                    | Persentase transaksi berhasil.         | Jumlah transaksi berhasil dibagi jumlah transaksi yang diamati, dikali 100%.                | Rasio (persen)    | Observasi                 |
| Hambatan (Y1d)             | Kejadian teknis atau non-teknis yang memperlambat, menghentikan, atau menyulitkan proses pembayaran.                                                       | Jenis, frekuensi, dan durasi hambatan. | Klasifikasi berdasarkan tabel kategori hambatan; dicatat dalam catatan lapangan.            | Nominal dan rasio | Observasi dan wawancara   |
| Skor SUS (Y2)              | Skor komposit 0–100 yang menggambarkan persepsi usability pengguna terhadap pembayaran QRIS.                                                               | Skor total SUS.                        | Kuesioner 10 item skala Likert 1–5; dihitung dengan rumus SUS.                              | Interval (0–100)  | Kuesioner                 |

Sumber: Diolah peneliti berdasarkan ISO (2018), Brooke (1996), dan Sauro & Lewis (2016)

### **3.4.3 Indikator, Instrumen, dan Sumber Data**

Tabel 3.3 merinci indikator, instrumen, skala, dan sumber data untuk setiap variabel. Tabel ini berfungsi sebagai penghubung antara definisi operasional dan teknik pengumpulan data pada bagian 3.7.

**Tabel 3.3 Indikator, Instrumen, Skala, dan Sumber Data**

| Variabel                | Indikator                                              | Instrumen                                     | Skala           | Sumber Data             |
| :---------------------- | :----------------------------------------------------- | :-------------------------------------------- | :-------------- | :---------------------- |
| Efisiensi: durasi       | Detik dari awal sampai konfirmasi                      | Lembar observasi dan _stopwatch_/video        | Rasio           | Transaksi               |
| Efisiensi: langkah      | Jumlah tindakan diskret                                | Lembar taksonomi langkah                      | Rasio           | Transaksi               |
| Efisiensi: keberhasilan | Persentase transaksi berhasil                          | Lembar observasi                              | Rasio           | Transaksi               |
| Efisiensi: hambatan     | Jenis dan frekuensi hambatan                           | Lembar kategori hambatan dan catatan lapangan | Nominal         | Transaksi dan wawancara |
| Usability               | Skor SUS 0–100                                         | Kuesioner SUS 10 item                         | Interval        | Pelanggan dan kasir     |
| Konteks                 | Peran, pengalaman, jenis perangkat, karakteristik UMKM | Lembar profil responden dan catatan lapangan  | Nominal/ordinal | Responden dan observasi |

Sumber: Diolah peneliti (2026)

## **3.5 Hipotesis Statistik**

Hipotesis statistik dirumuskan hanya untuk pertanyaan penelitian ketiga, yaitu perbandingan efisiensi antara QRIS statis dan QRIS dinamis. Pertanyaan penelitian pertama dan kedua bersifat deskriptif, sedangkan pertanyaan penelitian keempat bersifat eksploratif dan menghasilkan rekomendasi, sehingga tidak memerlukan hipotesis statistik. Perumusan hipotesis pada bagian ini tidak dimaksudkan untuk memaksakan pengujian inferensial pada data yang bersifat deskriptif, tetapi untuk menyediakan kerangka pengujian yang eksplisit apabila data memenuhi syarat.

Hipotesis statistik untuk durasi transaksi dirumuskan sebagai berikut.

H₀₁: Tidak terdapat perbedaan rata-rata durasi transaksi antara QRIS statis dan QRIS dinamis.

H₁₁: Terdapat perbedaan rata-rata durasi transaksi antara QRIS statis dan QRIS dinamis.

Hipotesis statistik untuk jumlah langkah dirumuskan sebagai berikut.

H₀₂: Tidak terdapat perbedaan rata-rata jumlah langkah transaksi antara QRIS statis dan QRIS dinamis.

H₁₂: Terdapat perbedaan rata-rata jumlah langkah transaksi antara QRIS statis dan QRIS dinamis.

Hipotesis statistik untuk tingkat keberhasilan dirumuskan sebagai berikut.

H₀₃: Tidak terdapat perbedaan proporsi keberhasilan transaksi antara QRIS statis dan QRIS dinamis.

H₁₃: Terdapat perbedaan proporsi keberhasilan transaksi antara QRIS statis dan QRIS dinamis.

Seluruh pengujian menggunakan uji dua sisi dengan taraf signifikansi α = 0,05. Pemilihan uji statistik tidak ditetapkan sebelum data diperiksa. Apabila data berdistribusi normal dan varians antar kelompok homogen, uji-t independen digunakan untuk durasi dan jumlah langkah. Apabila asumsi tersebut tidak terpenuhi, uji Mann-Whitney U digunakan sebagai alternatif non-parametrik. Apabila transaksi dapat dipasangkan berdasarkan UMKM atau karakteristik tertentu, uji-t berpasangan atau uji Wilcoxon digunakan sebagai analisis tambahan. Untuk tingkat keberhasilan, uji chi-square digunakan apabila seluruh sel memenuhi syarat frekuensi harapan, sedangkan uji Fisher exact digunakan apabila syarat tersebut tidak terpenuhi. Keputusan penggunaan uji dan hasil pemeriksaan asumsi dilaporkan secara transparan.

## **3.6 Data dan Sumber Data**

Data yang digunakan pada studi yang dilakukan terdiri atas data primer dan data sekunder, serta data kuantitatif dan data kualitatif. Data primer merupakan data yang dikumpulkan langsung oleh peneliti melalui observasi transaksi, kuesioner SUS, wawancara, dan dokumentasi lapangan. Data sekunder merupakan data pendukung yang diperoleh dari dokumen UMKM, standar QRIS, literatur ilmiah, dan sumber resmi lainnya. Data sekunder tidak digunakan untuk menggantikan data primer, tetapi untuk memahami konteks, memverifikasi prosedur, dan membantu interpretasi.

Data kuantitatif meliputi durasi transaksi, jumlah langkah, status keberhasilan, frekuensi hambatan, dan skor SUS. Data kualitatif meliputi catatan lapangan, transkrip wawancara, deskripsi hambatan, dan dokumentasi visual yang tidak memuat identitas. Tabel 3.4 merangkum jenis, sumber, dan kegunaan data.

**Tabel 3.4 Jenis dan Sumber Data**

| Jenis Data         | Bentuk Data                                                     | Sumber                        | Kegunaan                                            |
| :----------------- | :-------------------------------------------------------------- | :---------------------------- | :-------------------------------------------------- |
| Kuantitatif primer | Durasi, jumlah langkah, status keberhasilan, frekuensi hambatan | Observasi transaksi           | Menjawab pertanyaan efisiensi dan perbandingan QRIS |
| Kuantitatif primer | Skor SUS                                                        | Kuesioner pelanggan dan kasir | Menjawab pertanyaan usability                       |
| Kualitatif primer  | Transkrip wawancara                                             | Wawancara semi-terstruktur    | Menjelaskan hambatan, persepsi, dan saran perbaikan |
| Kualitatif primer  | Catatan lapangan dan dokumentasi                                | Observasi dan dokumentasi     | Triangulasi dan konteks                             |
| Sekunder           | Dokumen prosedur, standar QRIS, literatur                       | UMKM, ASPI/BI, jurnal         | Verifikasi prosedur dan interpretasi                |

Sumber: Diolah peneliti (2026)

Data yang dikumpulkan dibatasi pada data yang benar-benar diperlukan untuk menjawab pertanyaan penelitian. Peneliti tidak mengumpulkan nominal transaksi per pelanggan, identitas pelanggan, nomor referensi transaksi, nomor rekening UMKM, atau data sensitif lainnya. Apabila dokumentasi visual diperlukan, gambar diarahkan pada kode QR, perangkat, atau tata letak area pembayaran, bukan pada wajah, layar ponsel, atau struk pelanggan.

Matriks keselarasan antara rumusan masalah, data, instrumen, dan teknik analisis disajikan pada Tabel 3.5. Matriks ini digunakan sebagai kendali agar setiap pertanyaan penelitian memiliki data dan analisis yang sesuai.

**Tabel 3.5 Matriks Keselarasan Rumusan Masalah, Data, dan Analisis**

| Rumusan Masalah                                                 | Data yang Dibutuhkan                         | Instrumen                   | Teknik Analisis                                                      | Luaran             |
| :-------------------------------------------------------------- | :------------------------------------------- | :-------------------------- | :------------------------------------------------------------------- | :----------------- |
| 1. Bagaimana tingkat efisiensi pembayaran QRIS?                 | Durasi, langkah, keberhasilan, hambatan      | Protokol observasi          | Statistik deskriptif, proporsi, kategori hambatan                    | Profil efisiensi   |
| 2. Bagaimana tingkat usability pembayaran QRIS?                 | Skor SUS pelanggan dan kasir                 | Kuesioner SUS               | Skor komposit, deskriptif, interval kepercayaan                      | Profil usability   |
| 3. Apakah terdapat perbedaan efisiensi QRIS statis dan dinamis? | Durasi, langkah, keberhasilan per jenis QRIS | Protokol observasi          | Uji normalitas, uji-t/Mann-Whitney, chi-square/Fisher, _effect size_ | Hasil perbandingan |
| 4. Rekomendasi perbaikan apa yang dapat diberikan?              | Temuan kuantitatif dan kualitatif            | Wawancara, catatan lapangan | Analisis tematik, _joint display_, matriks dampak–upaya              | Rekomendasi        |

Sumber: Diolah peneliti (2026)

## **3.7 Teknik Pengumpulan Data**

### **3.7.1 Observasi Transaksi**

Observasi transaksi merupakan teknik utama untuk mengukur efisiensi. Observasi dilakukan secara terstruktur dengan menggunakan lembar observasi yang telah diuji coba. Sebelum observasi dimulai, peneliti mencatat identitas kode UMKM (bukan nama sebenarnya), jenis QRIS, tanggal, jam, peran pengguna, jenis perangkat, dan perkiraan kondisi jaringan. Data identitas UMKM diberi kode untuk menjaga kerahasiaan.

Titik awal transaksi ditetapkan pada saat kasir menyatakan total pembayaran atau pada saat pelanggan mulai membuka aplikasi pembayaran, mana yang lebih dahulu terjadi. Titik akhir ditetapkan pada saat aplikasi pembayaran menampilkan konfirmasi berhasil dan kasir menyatakan pembayaran diterima. Apabila kasir memerlukan pemeriksaan tambahan, waktu pemeriksaan tetap dihitung sampai kasir menyatakan transaksi selesai. Definisi ini digunakan secara konsisten untuk kedua jenis QRIS agar perbandingan durasi valid.

Jumlah langkah dihitung berdasarkan taksonomi berikut: (1) membuka aplikasi pembayaran, (2) memilih menu pemindaian atau pembayaran QR, (3) mengarahkan kamera ke kode QR, (4) menunggu kode terbaca, (5) memasukkan nominal (khusus QRIS statis), (6) memeriksa nominal dan nama merchant, (7) memilih metode pembayaran, (8) mengonfirmasi pembayaran, (9) melakukan otorisasi (PIN, biometrik, atau kata sandi), (10) menunggu proses, (11) menerima bukti pembayaran, dan (12) menunjukkan bukti kepada kasir. Langkah yang tidak muncul tidak dihitung. Apabila terjadi pengulangan langkah karena kesalahan, pengulangan tetap dihitung sebagai langkah tambahan dan dicatat sebagai hambatan. Perbedaan alur antara QRIS statis dan QRIS dinamis, khususnya keberadaan langkah memasukkan nominal, diilustrasikan pada Gambar 3.2.

![Gambar 3.2 Alur Pengukuran Durasi dan Jumlah Langkah Transaksi](figures/gambar-3.2-alur-pengukuran.png)

**Gambar 3.2 Alur Pengukuran Durasi dan Jumlah Langkah Transaksi**

Status keberhasilan diklasifikasikan menjadi tiga kategori, yaitu berhasil mandiri, berhasil dengan bantuan, dan gagal. Berhasil mandiri berarti transaksi selesai tanpa bantuan peneliti. Berhasil dengan bantuan berarti transaksi selesai setelah peneliti atau kasir memberikan petunjuk. Gagal berarti transaksi tidak selesai sampai batas waktu yang ditetapkan atau dibatalkan. Batas waktu maksimal untuk menyelesaikan satu transaksi ditetapkan 120 detik; apabila melewati batas tersebut, transaksi dicatat sebagai gagal dan pengamatan dihentikan untuk menghindari gangguan layanan.

Hambatan dicatat berdasarkan kategori teknis dan non-teknis. Hambatan teknis meliputi jaringan internet tidak stabil, kode QR tidak terbaca, aplikasi pembayaran mengalami galat, server lambat, perangkat mati, dan notifikasi pembayaran tidak muncul. Hambatan non-teknis meliputi kebingungan memasukkan nominal, salah memahami instruksi, ragu memilih metode pembayaran, antrean panjang, pencahayaan kurang, kode QR sulit dijangkau, dan komunikasi kasir–pelanggan yang tidak jelas. Setiap hambatan dicatat jenis, waktu kejadian, durasi, dan dampaknya terhadap transaksi. Klasifikasi hambatan yang digunakan pada studi yang dilakukan disajikan pada Tabel 3.6.

**Tabel 3.6 Klasifikasi Hambatan Pembayaran QRIS**

| Kategori   | Subkategori               | Contoh Kejadian                                                      |
| :--------- | :------------------------ | :------------------------------------------------------------------- |
| Teknis     | Jaringan dan konektivitas | Internet lambat, koneksi terputus, sinyal lemah                      |
| Teknis     | Perangkat dan antarmuka   | Kamera gagal fokus, aplikasi _freeze_, perangkat mati                |
| Teknis     | Sistem pembayaran         | Kode QR tidak terbaca, server lambat, notifikasi tidak muncul        |
| Non-teknis | Kesalahan pengguna        | Salah memasukkan nominal, salah memilih metode pembayaran            |
| Non-teknis | Kebingungan dan pemahaman | Tidak memahami instruksi, ragu mengonfirmasi, tidak menemukan tombol |
| Non-teknis | Lingkungan dan layanan    | Antrean panjang, pencahayaan kurang, kode QR sulit dijangkau         |
| Non-teknis | Komunikasi                | Instruksi kasir tidak jelas, pelanggan dan kasir saling menunggu     |

Sumber: Diolah peneliti (2026)

Kategori pada Tabel 3.6 tidak bersifat saling eksklusif secara mutlak karena satu kejadian dapat melibatkan lebih dari satu faktor. Apabila hal tersebut terjadi, pengamat mencatat kategori yang paling dominan menyebabkan perlambatan atau kegagalan, kemudian menambahkan catatan naratif mengenai faktor lain yang terlibat.

### **3.7.2 Usability Testing**

Usability testing dilaksanakan bersamaan dengan observasi transaksi agar pengukuran perilaku dan persepsi berada dalam konteks yang sama. Partisipan diberikan penjelasan singkat mengenai tujuan penelitian dan diminta menyelesaikan pembayaran seperti biasa. Peneliti tidak mengarahkan pilihan aplikasi pembayaran, metode otorisasi, atau cara memindai kode. Apabila partisipan bertanya, peneliti memberikan jawaban netral dan mencatat pertanyaan tersebut sebagai indikasi kebingungan.

Setelah transaksi selesai, peneliti melakukan _retrospective probing_ singkat untuk menggali alasan di balik tindakan partisipan, misalnya alasan memilih metode pembayaran tertentu atau kesulitan yang dialami. _Concurrent think-aloud_ tidak digunakan sebagai prosedur utama karena dapat mengganggu transaksi nyata dan mengubah perilaku partisipan. _Think-aloud_ hanya digunakan secara terbatas apabila partisipan bersedia dan kondisi memungkinkan.

Keberhasilan tugas diukur dengan kriteria yang sama seperti observasi transaksi, yaitu berhasil mandiri, berhasil dengan bantuan, atau gagal. Waktu penyelesaian tugas dicatat sebagai bagian dari durasi transaksi. Setelah tugas selesai, partisipan diminta mengisi kuesioner SUS dan, apabila bersedia, mengikuti wawancara singkat.

### **3.7.3 Kuesioner System Usability Scale**

Kuesioner SUS terdiri atas sepuluh pernyataan dengan skala Likert 1–5, dari “sangat tidak setuju” sampai “sangat setuju”. SUS telah digunakan secara luas dalam evaluasi usability dan memiliki bukti validitas serta konsistensi internal yang memadai (Bangor et al., 2008; Lewis & Sauro, 2009). Kuesioner diberikan setelah partisipan menyelesaikan transaksi, bukan sebelum atau selama transaksi, agar penilaian didasarkan pada pengalaman yang baru saja dialami. Kuesioner disajikan dalam Bahasa Indonesia dan dilengkapi dengan versi asli Bahasa Inggris pada lampiran untuk menjaga ketertelusuran.

Tabel 3.7 menyajikan kisi-kisi kuesioner SUS beserta arah penskorannya. Item ganjil bersifat positif, sedangkan item genap bersifat negatif. Arah penskoran ini harus dipahami sebelum penghitungan skor dilakukan.

**Tabel 3.7 Kisi-kisi Instrumen System Usability Scale**

| No. | Pernyataan (Bahasa Indonesia)                                                                     | Arah    | Penskoran          |
| :-- | :------------------------------------------------------------------------------------------------ | :------ | :----------------- |
| 1   | Saya ingin sering menggunakan sistem pembayaran QRIS ini.                                         | Positif | Skor = respons − 1 |
| 2   | Saya merasa sistem pembayaran QRIS ini terlalu rumit.                                             | Negatif | Skor = 5 − respons |
| 3   | Saya merasa sistem pembayaran QRIS ini mudah digunakan.                                           | Positif | Skor = respons − 1 |
| 4   | Saya membutuhkan bantuan teknis untuk dapat menggunakan sistem pembayaran QRIS ini.               | Negatif | Skor = 5 − respons |
| 5   | Saya merasa berbagai fungsi dalam sistem pembayaran QRIS ini berjalan dengan baik.                | Positif | Skor = respons − 1 |
| 6   | Saya merasa terlalu banyak ketidakkonsistenan dalam sistem pembayaran QRIS ini.                   | Negatif | Skor = 5 − respons |
| 7   | Saya membayangkan sebagian besar orang akan cepat belajar menggunakan sistem pembayaran QRIS ini. | Positif | Skor = respons − 1 |
| 8   | Saya merasa sistem pembayaran QRIS ini sangat canggung untuk digunakan.                           | Negatif | Skor = 5 − respons |
| 9   | Saya merasa percaya diri ketika menggunakan sistem pembayaran QRIS ini.                           | Positif | Skor = respons − 1 |
| 10  | Saya perlu belajar banyak hal sebelum dapat menggunakan sistem pembayaran QRIS ini.               | Negatif | Skor = 5 − respons |

Sumber: Diadaptasi dari Brooke (1996) dan Lewis (2018)

### **3.7.4 Wawancara Semi-terstruktur**

Wawancara dilakukan dengan pelanggan dan kasir/pengelola UMKM yang dipilih secara purposif. Wawancara bertujuan menggali pengalaman penggunaan QRIS, persepsi kemudahan dan kejelasan, kepercayaan terhadap transaksi, hambatan yang pernah dialami, serta saran perbaikan. Wawancara berlangsung sekitar 20–30 menit dan dilakukan di tempat yang tenang, tanpa mengganggu operasional UMKM.

Pedoman wawancara bersifat semi-terstruktur, artinya peneliti menggunakan daftar topik utama, tetapi tetap memberi ruang untuk pertanyaan lanjutan sesuai jawaban informan. Topik wawancara mencakup: (a) pengalaman menggunakan QRIS statis dan dinamis, (b) langkah yang dirasa paling mudah dan paling sulit, (c) kejelasan informasi nominal dan nama merchant, (d) kepercayaan terhadap bukti pembayaran, (e) hambatan teknis dan non-teknis, (f) strategi yang digunakan ketika menghadapi hambatan, dan (g) saran perbaikan untuk UMKM dan penyedia aplikasi.

Wawancara direkam dengan izin informan. Apabila informan tidak bersedia direkam, peneliti membuat catatan tertulis dan merangkum jawaban pada akhir sesi. Transkrip dibuat secara _verbatim_ dan dianonimkan dengan mengganti nama informan menggunakan kode, misalnya P-01 untuk pelanggan dan K-01 untuk kasir. Rekaman asli disimpan terpisah dari transkrip dan dihapus setelah analisis selesai.

### **3.7.5 Dokumentasi**

Dokumentasi digunakan untuk melengkapi data observasi dan wawancara. Dokumentasi meliputi catatan lapangan, foto tata letak area pembayaran, foto tampilan kode QR tanpa identitas, tangkapan layar antarmuka aplikasi pembayaran (tanpa data pribadi), dan dokumen prosedur pembayaran yang dimiliki UMKM. Dokumentasi tidak digunakan untuk mengumpulkan data pribadi atau data transaksi yang sensitif.

Catatan lapangan dibuat segera setelah observasi untuk merekam konteks yang tidak tertangkap oleh lembar observasi, misalnya kondisi antrean, pencahayaan, gangguan dari pihak lain, dan perilaku kasir. Catatan lapangan diberi tanggal, kode UMKM, dan kode pengamat untuk menjaga ketertelusuran.

### **3.7.6 Uji Coba Instrumen**

Uji coba instrumen dilakukan sebelum pengumpulan data utama pada satu UMKM dan sejumlah kecil partisipan yang tidak termasuk dalam sampel utama. Uji coba bertujuan memeriksa kejelasan instruksi, kelayakan waktu pengamatan, konsistensi kategori langkah dan hambatan, serta keterbacaan kuesioner SUS versi Bahasa Indonesia. Hasil uji coba digunakan untuk memperbaiki formulir, menyesuaikan urutan pertanyaan, dan melatih pengamat.

Uji coba tidak dimaksudkan untuk menghasilkan data penelitian, tetapi untuk memastikan instrumen dapat digunakan secara konsisten di lapangan. Perbaikan instrumen didokumentasikan dalam catatan revisi instrumen. Apabila terjadi perubahan besar, uji coba diulang pada sejumlah kecil transaksi.

## **3.8 Teknik Keabsahan Data**

### **3.8.1 Validitas dan Reliabilitas Data Kuantitatif**

Untuk instrumen SUS, validitas isi diperiksa melalui telaah instrumen oleh pembimbing atau ahli usability, terutama untuk memastikan bahwa terjemahan Bahasa Indonesia mempertahankan makna item asli. Proses penerjemahan dilakukan secara hati-hati, termasuk penerjemahan balik (_back translation_) apabila memungkinkan, untuk mengurangi pergeseran makna. Uji coba instrumen digunakan untuk memeriksa keterbacaan dan konsistensi jawaban.

Reliabilitas internal SUS akan diperiksa menggunakan koefisien Cronbach’s alpha apabila jumlah responden mencukupi. Nilai alpha yang tinggi menunjukkan konsistensi internal antaritem, tetapi tidak secara otomatis membuktikan validitas konstruk. Atas dasar tersebut, hasil alpha dilaporkan bersama statistik deskriptif item dan korelasi item–total. Peneliti tidak mengklaim bahwa uji validitas dan reliabilitas telah dilakukan sebelum data dikumpulkan; seluruh klaim akan didasarkan pada hasil uji yang sebenarnya.

Untuk data observasi, keabsahan diupayakan melalui protokol pengamatan yang terstandardisasi, pelatihan pengamat, dan penggunaan definisi operasional yang sama untuk setiap transaksi. Pada sebagian sesi, dua pengamat mencatat secara independen untuk menghitung kesepakatan antar-pengamat. Kesepakatan untuk kategori keberhasilan dan jenis hambatan diukur dengan koefisien kappa Cohen (Cohen, 1960), sedangkan kesepakatan untuk durasi diperiksa melalui selisih waktu antar-pengamat. Nilai kesepakatan yang rendah akan ditindaklanjuti dengan klarifikasi definisi dan pengamatan ulang, bukan diabaikan.

### **3.8.2 Kredibilitas dan Dependabilitas Data Kualitatif**

Keabsahan data kualitatif mengacu pada kriteria kredibilitas, transferabilitas, dependabilitas, dan konfirmabilitas (Lincoln & Guba, 1985). Kredibilitas dicapai melalui triangulasi sumber dan teknik, yaitu membandingkan data wawancara dengan data observasi dan dokumentasi. Apabila informan menyatakan suatu hambatan, peneliti memeriksa apakah hambatan tersebut juga tercatat dalam observasi atau catatan lapangan. _Member checking_ dilakukan dengan meminta informan mengonfirmasi ringkasan hasil wawancara atau transkrip yang telah dianonimkan.

Transferabilitas didukung dengan deskripsi konteks yang rinci (_thick description_), meliputi karakteristik UMKM, jenis QRIS, kondisi area pembayaran, dan profil informan. Dependabilitas didukung dengan jejak audit (_audit trail_), yaitu dokumentasi tahapan penelitian, perubahan instrumen, keputusan analisis, dan alasan di balik keputusan tersebut. Konfirmabilitas didukung dengan refleksivitas peneliti, yaitu kesadaran akan posisi, asumsi, dan potensi bias peneliti selama pengumpulan dan analisis data.

### **3.8.3 Keabsahan Pengukuran Efisiensi**

Pengukuran efisiensi memiliki risiko bias yang berbeda dari pengukuran persepsi. Untuk mengurangi bias, titik awal dan titik akhir transaksi didefinisikan secara operasional dan digunakan secara konsisten. Pengukuran waktu dilakukan dengan perangkat yang sama pada setiap sesi, dan pengamat mencatat waktu secara bersamaan dengan video atau _stopwatch_ untuk memungkinkan pemeriksaan ulang. Apabila terjadi perbedaan antara catatan pengamat dan video, video digunakan sebagai sumber utama.

Jumlah langkah dihitung berdasarkan taksonomi yang telah ditetapkan sebelum pengamatan. Pengamat tidak menambah atau mengurangi kategori langkah selama pengamatan berlangsung. Apabila muncul langkah baru yang tidak tercakup dalam taksonomi, langkah tersebut dicatat sebagai “langkah lain” dan dijelaskan dalam catatan lapangan, kemudian dipertimbangkan untuk revisi taksonomi pada analisis.

## **3.9 Teknik Analisis Data**

### **3.9.1 Persiapan dan Pembersihan Data**

Data mentah dari lembar observasi, kuesioner, dan transkrip terlebih dahulu diperiksa kelengkapannya. Data yang tidak lengkap diberi kode alasan, misalnya transaksi terputus, perangkat mati, atau responden tidak menyelesaikan kuesioner. Data yang memenuhi kriteria inklusi dimasukkan ke dalam basis data dengan kode unik untuk setiap transaksi dan responden. Pemeriksaan dilakukan untuk mendeteksi duplikasi, nilai di luar rentang, dan ketidakkonsistenan antara lembar observasi dan video.

Data durasi diperiksa untuk mengidentifikasi _outlier_. _Outlier_ tidak langsung dihapus, tetapi diperiksa konteksnya melalui catatan lapangan. Apabila _outlier_ disebabkan oleh kejadian yang tidak relevan dengan proses pembayaran, misalnya gangguan listrik atau interupsi pihak ketiga, data diberi catatan khusus dan dianalisis dengan dan tanpa _outlier_ sebagai analisis sensitivitas. Keputusan akhir mengenai _outlier_ dilaporkan secara transparan.

### **3.9.2 Analisis Deskriptif Efisiensi**

Analisis deskriptif digunakan untuk menggambarkan durasi transaksi, jumlah langkah, tingkat keberhasilan, dan hambatan. Untuk data numerik, dilaporkan rata-rata (_mean_), median, simpangan baku, nilai minimum, nilai maksimum, dan interval kepercayaan 95%. Rata-rata dihitung dengan rumus:

\[
\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}
\]

dengan \(x_i\) adalah nilai observasi ke-\(i\) dan \(n\) adalah jumlah observasi. Simpangan baku dihitung dengan rumus:

\[
s = \sqrt{\frac{\sum_{i=1}^{n}(x_i - \bar{x})^2}{n-1}}
\]

Median digunakan sebagai ukuran pemusatan alternatif apabila distribusi data miring atau terdapat _outlier_. Penyajian rata-rata dan median secara bersamaan membantu pembaca memahami bentuk distribusi dan tidak hanya mengandalkan satu ukuran.

### **3.9.3 Analisis Tingkat Keberhasilan**

Tingkat keberhasilan dihitung sebagai proporsi transaksi berhasil terhadap seluruh transaksi yang diamati. Rumusnya adalah:

\[
\text{Tingkat Keberhasilan} = \frac{\text{jumlah transaksi berhasil}}{\text{jumlah transaksi yang diamati}} \times 100\%
\]

Transaksi berhasil mencakup berhasil mandiri dan berhasil dengan bantuan, sedangkan transaksi gagal dipisahkan sebagai kategori tersendiri. Selain persentase total, dilaporkan pula persentase untuk masing-masing jenis QRIS dan masing-masing kategori kegagalan. Perbedaan proporsi antara QRIS statis dan dinamis diuji dengan chi-square atau Fisher exact sesuai syarat frekuensi harapan.

### **3.9.4 Analisis Hambatan**

Hambatan dianalisis melalui dua tahap. Pertama, setiap kejadian hambatan dikodekan berdasarkan kategori yang telah ditetapkan, yaitu teknis dan non-teknis, dengan subkategori yang lebih rinci. Kedua, frekuensi dan persentase setiap kategori dihitung, baik secara keseluruhan maupun berdasarkan jenis QRIS. Hambatan yang bersifat kualitatif, misalnya kebingungan pengguna, dianalisis lebih lanjut melalui analisis tematik terhadap catatan lapangan dan transkrip wawancara.

Hasil analisis hambatan disajikan dalam tabel frekuensi dan, apabila relevan, dalam diagram yang menunjukkan proporsi kategori. Kutipan wawancara digunakan untuk memperjelas penyebab dan dampak hambatan, bukan untuk menggantikan data frekuensi.

### **3.9.5 Penghitungan Skor System Usability Scale**

Skor SUS dihitung melalui tiga langkah. Pertama, untuk item ganjil (1, 3, 5, 7, dan 9), skor item dihitung dengan mengurangi respons dengan 1. Kedua, untuk item genap (2, 4, 6, 8, dan 10), skor item dihitung dengan mengurangi 5 dengan respons. Ketiga, seluruh skor item dijumlahkan, kemudian dikalikan dengan 2,5 untuk menghasilkan skor akhir dalam rentang 0–100.

Rumus skor SUS adalah:

\[
\text{Skor SUS} = \left( \sum_{i=1}^{5} (R_{2i-1} - 1) + \sum_{i=1}^{5} (5 - R_{2i}) \right) \times 2{,}5
\]

dengan \(R_j\) adalah respons pada item ke-\(j\). Sebagai contoh, apabila respons responden adalah 4, 2, 5, 1, 4, 3, 5, 2, 4, dan 4, maka skor item ganjil adalah 3, 4, 3, 4, dan 3, sedangkan skor item genap adalah 3, 4, 2, 3, dan 1. Jumlah seluruh skor item adalah 30, sehingga skor SUS responden tersebut adalah 30 × 2,5 = 75.

Skor SUS dihitung untuk setiap responden, kemudian dianalisis pada tingkat kelompok. Untuk setiap kelompok, dilaporkan rata-rata, median, simpangan baku, nilai minimum, nilai maksimum, dan interval kepercayaan 95%. Skor SUS tidak dihitung dengan menjumlahkan respons mentah tanpa pembalikan item, karena cara tersebut akan menghasilkan nilai yang tidak valid.

### **3.9.6 Interpretasi Skor System Usability Scale**

Interpretasi skor SUS dilakukan dengan membandingkan skor rata-rata kelompok terhadap acuan yang telah ditetapkan dalam literatur. Skor 68 umumnya digunakan sebagai rata-rata lintas studi dan sering dianggap sebagai batas antara usability di bawah rata-rata dan di atas rata-rata (Sauro & Lewis, 2016). Skor di atas 85 menunjukkan usability yang sangat baik, skor 75–85 menunjukkan usability yang baik, sedangkan skor di bawah 51 menunjukkan masalah usability yang serius. Interpretasi juga mempertimbangkan sebaran skor dan interval kepercayaan, bukan hanya nilai rata-rata.

Tabel 3.8 menyajikan pedoman interpretasi yang digunakan pada studi yang dilakukan. Pedoman ini bersifat deskriptif dan tidak menggantikan analisis kontekstual terhadap hambatan yang ditemukan.

**Tabel 3.8 Pedoman Interpretasi Skor SUS**

| Rentang Skor | Kategori Deskriptif | Interpretasi Umum                                               |
| :----------- | :------------------ | :-------------------------------------------------------------- |
| 86–100       | Sangat baik         | Pengguna menilai sistem sangat mudah dan nyaman digunakan       |
| 75–85        | Baik                | Pengguna menilai sistem mudah digunakan dengan sedikit hambatan |
| 68–74        | Di atas rata-rata   | Usability relatif baik, tetapi masih ada ruang perbaikan        |
| 51–67        | Di bawah rata-rata  | Terdapat hambatan yang perlu diperbaiki                         |
| 0–50         | Kurang              | Terdapat masalah usability yang serius                          |

Sumber: Diolah peneliti berdasarkan Sauro & Lewis (2016) dan Bangor et al. (2009)

Skor SUS juga dibandingkan antar kelompok pengguna, misalnya pelanggan dan kasir, untuk melihat apakah ada perbedaan persepsi. Perbandingan ini bersifat eksploratif dan tidak dirumuskan sebagai hipotesis utama. Apabila data tidak berdistribusi normal, perbandingan dilakukan dengan uji Mann-Whitney U.

### **3.9.7 Analisis Perbandingan QRIS Statis dan QRIS Dinamis**

Sebelum pengujian hipotesis, dilakukan pemeriksaan asumsi. Normalitas distribusi data diperiksa dengan uji Shapiro-Wilk karena ukuran sampel per kelompok relatif kecil (Shapiro & Wilk, 1965). Homogenitas varians diperiksa dengan uji Levene. Apabila data berdistribusi normal dan varians homogen, uji-t independen digunakan untuk membandingkan rata-rata durasi dan jumlah langkah. Apabila salah satu asumsi tidak terpenuhi, uji Mann-Whitney U digunakan sebagai alternatif non-parametrik.

Untuk data berpasangan, misalnya apabila transaksi statis dan dinamis dapat dipasangkan berdasarkan UMKM atau karakteristik tertentu, uji-t berpasangan digunakan apabila perbedaan berdistribusi normal, sedangkan uji Wilcoxon digunakan apabila asumsi normalitas tidak terpenuhi. Untuk tingkat keberhasilan, uji chi-square digunakan apabila seluruh sel memenuhi syarat frekuensi harapan minimal 5; apabila tidak, uji Fisher exact digunakan.

Selain nilai p, dilaporkan ukuran efek (_effect size_). Untuk uji-t, digunakan Cohen’s _d_ dengan interpretasi kecil (0,20), sedang (0,50), dan besar (0,80) (Cohen, 1988). Untuk Mann-Whitney, digunakan korelasi peringkat _r_ = Z/√N. Untuk chi-square, digunakan Cramér’s V. Ukuran efek penting karena nilai p saja tidak menunjukkan besarnya perbedaan yang ditemukan.

Karena terdapat tiga pengujian utama pada keluarga hipotesis yang sama, yaitu durasi, jumlah langkah, dan tingkat keberhasilan, dilakukan pemeriksaan sensitivitas dengan koreksi Bonferroni pada taraf α = 0,05/3 ≈ 0,017. Hasil utama tetap dilaporkan pada taraf α = 0,05, sedangkan hasil koreksi Bonferroni dilaporkan sebagai pemeriksaan ketahanan (_robustness check_). Tabel 3.9 merangkum rencana analisis untuk setiap pertanyaan penelitian.

**Tabel 3.9 Rencana Analisis Data**

| Pertanyaan Penelitian     | Data                                    | Uji/Analisis                                    | Asumsi/Kriteria                 | Luaran                            |
| :------------------------ | :-------------------------------------- | :---------------------------------------------- | :------------------------------ | :-------------------------------- |
| Efisiensi (deskriptif)    | Durasi, langkah, keberhasilan, hambatan | Statistik deskriptif, proporsi, frekuensi       | Tidak ada asumsi inferensial    | Rata-rata, median, SD, persentase |
| Usability (deskriptif)    | Skor SUS                                | Skor komposit, deskriptif, interval kepercayaan | Tidak ada asumsi inferensial    | Rata-rata, median, SD, CI 95%     |
| Perbandingan durasi       | Durasi per jenis QRIS                   | Uji-t independen atau Mann-Whitney U            | Normalitas Shapiro-Wilk, Levene | Nilai p, _effect size_            |
| Perbandingan langkah      | Jumlah langkah per jenis QRIS           | Uji-t independen atau Mann-Whitney U            | Normalitas Shapiro-Wilk, Levene | Nilai p, _effect size_            |
| Perbandingan keberhasilan | Status berhasil/gagal per jenis QRIS    | Chi-square atau Fisher exact                    | Frekuensi harapan ≥ 5           | Nilai p, Cramér’s V               |
| Hambatan                  | Kategori hambatan                       | Frekuensi, persentase, tabulasi silang          | Kategori saling eksklusif       | Distribusi hambatan               |
| Kualitatif                | Transkrip, catatan lapangan             | Analisis tematik                                | Kejenuhan data                  | Tema dan kutipan                  |
| Integrasi                 | Temuan kuantitatif dan kualitatif       | _Joint display_                                 | Kesesuaian dan kontradiksi      | Interpretasi dan rekomendasi      |

Sumber: Diolah peneliti (2026)

### **3.9.8 Analisis Data Kualitatif**

Analisis data kualitatif menggunakan analisis tematik dengan enam tahap (Braun & Clarke, 2006). Tahap pertama adalah membiasakan diri dengan data (_familiarization_), yaitu membaca transkrip dan catatan lapangan berulang kali untuk memahami keseluruhan isi. Tahap kedua adalah menghasilkan kode awal (_generating initial codes_) dengan menandai segmen data yang relevan dengan efisiensi, usability, hambatan, dan rekomendasi. Tahap ketiga adalah mencari tema (_searching for themes_) dengan mengelompokkan kode-kode yang memiliki makna serupa.

Tahap keempat adalah meninjau tema (_reviewing themes_) untuk memastikan tema konsisten dengan data dan tidak tumpang tindih. Tahap kelima adalah mendefinisikan dan menamai tema (_defining and naming themes_) agar setiap tema memiliki batasan yang jelas. Tahap keenam adalah menyusun laporan (_producing the report_) dengan menyajikan tema, kutipan pendukung, dan hubungan antartema. Proses pengodean dilakukan secara manual atau dengan bantuan perangkat lunak analisis kualitatif, dan jejak pengodean disimpan sebagai bagian dari audit trail. Tahapan kondensasi data, penyajian data, dan penarikan kesimpulan mengikuti praktik analisis data kualitatif yang sistematis (Miles et al., 2014).

### **3.9.9 Integrasi Temuan dan Perumusan Rekomendasi**

Integrasi dilakukan dengan menyusun _joint display_ yang mempertemukan temuan kuantitatif dan kualitatif. Setiap baris _joint display_ memuat temuan kuantitatif, penjelasan kualitatif, interpretasi, dan implikasi. Misalnya, apabila durasi QRIS statis lebih lama daripada QRIS dinamis, kutipan wawancara digunakan untuk menjelaskan apakah perbedaan tersebut terjadi karena langkah memasukkan nominal, kebingungan, atau faktor teknis. Apabila temuan kuantitatif dan kualitatif bertentangan, kontradiksi tersebut dilaporkan dan dianalisis, bukan diabaikan.

Rekomendasi disusun berdasarkan temuan yang memiliki dasar empiris dan diprioritaskan menggunakan matriks dampak–upaya (_impact–effort matrix_). Rekomendasi dengan dampak tinggi dan upaya rendah ditempatkan sebagai prioritas utama, sedangkan rekomendasi dengan dampak tinggi tetapi upaya besar ditempatkan sebagai prioritas jangka menengah. Setiap rekomendasi dikaitkan dengan temuan yang mendasarinya, sehingga pembaca dapat menelusuri alasan di balik setiap saran.

## **3.10 Etika Penelitian**

Penelitian ini melibatkan manusia sebagai partisipan dan mengamati proses pembayaran yang mengandung informasi sensitif. Atas dasar tersebut, prinsip etika penelitian diterapkan secara eksplisit. Sebelum pengumpulan data, peneliti menjelaskan tujuan penelitian, prosedur, risiko, manfaat, dan hak partisipan. Partisipan memberikan persetujuan secara sadar (_informed consent_) tanpa paksaan. Partisipasi bersifat sukarela, dan partisipan berhak menolak atau mengundurkan diri kapan saja tanpa konsekuensi.

Identitas partisipan dan UMKM dirahasiakan. Nama partisipan diganti dengan kode, sedangkan nama UMKM diganti dengan kode lokasi. Data yang dapat mengidentifikasi individu, seperti nomor telepon, alamat, atau akun media sosial, tidak dikumpulkan. Apabila dokumentasi visual diperlukan, wajah, layar ponsel, dan struk pelanggan tidak difoto. Rekaman wawancara disimpan dalam folder terenkripsi dan hanya dapat diakses oleh peneliti. Rekaman dihapus setelah transkrip dan analisis selesai.

Penelitian ini tidak mengumpulkan nominal transaksi per pelanggan, nomor referensi transaksi, identitas pelanggan, atau data rekening UMKM. Data yang dicatat adalah durasi, jumlah langkah, status keberhasilan, kategori hambatan, dan skor SUS. Pembatasan ini diterapkan untuk meminimalkan data (_data minimization_) dan melindungi privasi pihak yang terlibat. Apabila peneliti memerlukan informasi tambahan untuk keperluan analisis, informasi tersebut diminta dalam bentuk kategori, bukan data mentah yang dapat mengidentifikasi transaksi.

Peneliti memperoleh izin dari pemilik atau pengelola UMKM sebelum melakukan observasi dan wawancara. Izin mencakup penjelasan mengenai waktu pengamatan, area yang diamati, dan penggunaan data untuk kepentingan akademik. Peneliti berkomitmen tidak mengganggu operasional UMKM dan tidak mempengaruhi keputusan pelanggan untuk bertransaksi. Apabila terjadi situasi yang berpotensi merugikan UMKM atau pelanggan, pengamatan dihentikan.

Hasil penelitian disajikan secara jujur dan tidak dimanipulasi. Data yang tidak lengkap atau tidak memenuhi kriteria dilaporkan sebagai keterbatasan, bukan dihilangkan tanpa penjelasan. Kutipan wawancara disajikan sesuai konteks dan tidak dipotong sedemikian rupa sehingga mengubah makna. Peneliti juga menyatakan tidak memiliki konflik kepentingan dengan UMKM, penyedia aplikasi pembayaran, atau pihak lain yang terkait dengan objek penelitian.

## **DAFTAR PUSTAKA**

Bangor, A., Kortum, P. T., & Miller, J. T. (2008). An empirical evaluation of the System Usability Scale. _International Journal of Human–Computer Interaction, 24_(6), 574–594. https://doi.org/10.1080/10447310802205776

Bangor, A., Kortum, P., & Miller, J. (2009). Determining what individual SUS scores mean: Adding an adjective rating scale. _Journal of Usability Studies, 4_(3), 114–123.

Braun, V., & Clarke, V. (2006). Using thematic analysis in psychology. _Qualitative Research in Psychology, 3_(2), 77–101. https://doi.org/10.1191/1478088706qp063oa

Brooke, J. (1996). SUS: A “quick and dirty” usability scale. Dalam P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), _Usability evaluation in industry_ (hlm. 189–194). Taylor & Francis.

Cohen, J. (1960). A coefficient of agreement for nominal scales. _Educational and Psychological Measurement, 20_(1), 37–46. https://doi.org/10.1177/001316446002000104

Cohen, J. (1988). _Statistical power analysis for the behavioral sciences_ (2nd ed.). Lawrence Erlbaum.

Creswell, J. W., & Plano Clark, V. L. (2018). _Designing and conducting mixed methods research_ (3rd ed.). SAGE.

Fetters, M. D., Curry, L. A., & Creswell, J. W. (2013). Achieving integration in mixed methods designs—Principles and practices. _Health Services Research, 48_(6pt2), 2134–2156. https://doi.org/10.1111/1475-6773.12117

Field, A. (2018). _Discovering statistics using IBM SPSS Statistics_ (5th ed.). SAGE.

Guest, G., Bunce, A., & Johnson, L. (2006). How many interviews are enough? An experiment with data saturation and variability. _Field Methods, 18_(1), 59–82. https://doi.org/10.1177/1525822X05279903

Hwang, W., & Salvendy, G. (2010). Number of people required for usability evaluation: The 10±2 rule. _Communications of the ACM, 53_(5), 130–133. https://doi.org/10.1145/1735223.1735255

International Organization for Standardization. (2018). _ISO 9241-11:2018 Ergonomics of human–system interaction—Part 11: Usability: Definitions and concepts_. https://www.iso.org/standard/63500.html

Lewis, J. R. (2018). The System Usability Scale: Past, present, and future. _International Journal of Human–Computer Interaction, 34_(7), 577–590. https://doi.org/10.1080/10447318.2018.1455307

Lewis, J. R., & Sauro, J. (2009). The factor structure of the System Usability Scale. Dalam M. Kurosu (Ed.), _Human centered design_ (LNCS 5619, hlm. 94–103). Springer. https://doi.org/10.1007/978-3-642-02806-9_12

Lincoln, Y. S., & Guba, E. G. (1985). _Naturalistic inquiry_. SAGE.

Miles, M. B., Huberman, A. M., & Saldaña, J. (2014). _Qualitative data analysis: A methods sourcebook_ (3rd ed.). SAGE.

Nielsen, J. (1994). _Usability engineering_. Morgan Kaufmann.

Rubin, J., & Chisnell, D. (2008). _Handbook of usability testing: How to plan, design, and conduct effective tests_ (2nd ed.). Wiley.

Sauro, J., & Lewis, J. R. (2016). _Quantifying the user experience: Practical statistics for user research_ (2nd ed.). Morgan Kaufmann.

Setiawan, I. W. A., & Mahyuni, L. P. (2020). QRIS di mata UMKM: Eksplorasi persepsi dan intensi UMKM menggunakan QRIS. _E-Jurnal Ekonomi dan Bisnis Universitas Udayana, 9_(10), 921–946. https://doi.org/10.24843/EEB.2020.v09.i10.p01

Shapiro, S. S., & Wilk, M. B. (1965). An analysis of variance test for normality (complete samples). _Biometrika, 52_(3–4), 591–611. https://doi.org/10.1093/biomet/52.3-4.591

Tullis, T., & Albert, B. (2013). _Measuring the user experience: Collecting, analyzing, and presenting usability metrics_ (2nd ed.). Morgan Kaufmann.

Yuliati, T., & Handayani, T. (2021). Pendampingan penggunaan aplikasi digital QRIS sebagai alat pembayaran pada UMKM. _Community Development Journal, 2_(3), 811–816.

[image1]: data:image/png;base64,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
[image2]: data:image/png;base64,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
