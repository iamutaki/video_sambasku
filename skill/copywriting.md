# Copywriting video pendek SambasKu

Rujukan dari `SKILL.md` (inti). Kapan dibaca: tahap naskah, saat memilih sudut cerita, menulis, menyunting, dan menyiapkan teks cover serta caption unggahan. Aturan format, suara, seruan, dan batas kata tetap di [narasi.md](narasi.md); kalau bertentangan, `narasi.md` yang menang. Contoh di sini usulan kreatif. Rekaman dan naskah final yang sudah disetujui Tuan tidak diubah.

## 1. Mulai dari satu kejadian, bukan dari fitur

Cari momen saat penonton bisa bilang "aku juga". Isi kalimat kerja ini di Brainstorming, dengan bahasa tokohnya:

> Aku mau ___, tapi ___. Begitu aku ___, ternyata ___. Penonton bisa melihatnya di ___.

Bagian terakhir menunjuk satu bukti yang bisa ditampilkan. Kalau belum ada, catat layarnya di `requirement.md` atau pilih sudut yang punya bukti. Bedakan kejadian rekaan tokoh dari angka dan klaim produk. Jangan menjanjikan kenaikan penonton, hasil belajar, atau usulan pasti diterima.

Nama fitur diganti akibatnya di hidup orang. Fitur baru disebut sesudah penonton peduli.

| Kalimat fitur | Kalimat akibat |
|---|---|
| "Ada kalender acara." | "Festivalnya sudah bubar, kamu baru lihat posternya." |
| "Ada ikon lonceng." | "Usulanmu disetujui tiga hari lalu, dan kamu nggak tahu." |
| "Kartu bisa dibagikan." | "Foto kopimu tetap tampil, sekarang ada katanya." |

## 2. Tiga detik pertama

**Yang terukur dari rekaman 14 sampai 26.** Pembuka yang langsung masuk isi (18, 19, 21) memuat 8 sampai 10 kata dalam tiga detik. Yang dimulai "Ketua," menahan kata kedua sampai 0,76 dtk paling cepat dan 1,88 dtk di 26, sehingga "kopi" baru terdengar di 3,51 dtk. Selain lebih lambat, polanya sudah hafal: 18 dari 21 naskah 14 sampai 34 dibuka dengan kata itu, termasuk 22 sampai 34 tanpa putus. Data tonton belum ada, jadi pengaruhnya ke retensi masih dugaan yang layak diuji.

- **Kata konkret dulu, sapaan belakangan.** Murid tetap memanggil "Ketua", posisinya saja yang pindah ke tengah atau akhir kalimat.
- **Pembuka tidak memakai kata pertama yang sama dengan episode sebelumnya.** `check_narasi.py --copy` menampilkan pengulangannya.
- **Baca keras sambil menghitung tiga detik.** Kalau masalahnya belum terdengar, potong kata di depannya.
- **Putar di kepala tanpa suara.** Teks hook 3 sampai 6 kata menambah konteks yang belum ada di gambar, bukan menyalin ucapan. Kalau suara sudah final, masalahnya ditampilkan lewat gambar dan teks sejak frame 0.

Tulis tiga calon pembuka dari pola yang berbeda, lalu pilih satu. Mengganti satu kata sifat tidak dihitung sebagai calon baru.

| Pola | Contoh | Gambar di frame 0 | Yang ditahan |
|---|---|---|---|
| Rugi kecil yang lucu | NAPI: "Festival lewat lagi! Posternya ketimbun stiker, Ketua!" | poster tertimbun stiker selamat pagi | cara supaya tidak ketinggalan |
| Fakta yang terdengar salah | ENGGAR: "Disetujui tiga hari lalu, aku baru tahu!" | kartu "Disetujui" berdebu | kenapa kabarnya tidak sampai |
| Salah paham | ARMAN: "Kosong! Bekesah-ku rusak, Ketua?" | halaman kosong, Arman mengetuk-ngetuk ponsel | alasan halaman itu kosong |
| Pertanyaan yang janggal | RINO: "Kamus bisa FYP juga, Ketua?" | kartu kata bergaya video pendek | kata apa yang lagi rame |
| Benda yang bikin bingung | ARMAN: "Kotak kosong sebanyak ini buat apa, Ketua?" | papan penuh kotak kosong | siapa yang boleh mengisi |
| Terlalu percaya diri | IBNUL: "Minggu ini pasti aku juara satu!" | Ibnul sudah berdiri di podium | peringkat sebenarnya |
| Tantangan ke penonton (dipakai 18) | GUFRON: "Lima kata Sambas dalam sembilan puluh detik. Kamu sanggup?" | hitungan mundur berjalan | jawaban terakhir |

Pilih yang buktinya ada dan tujuannya cocok: tutorial cocok dengan rugi kecil atau salah paham, kosakata dengan tebak arti, ajakan mengisi data dengan benda yang bikin bingung. Jangan membuat tombol, angka, atau pesan error palsu demi hook.

## 3. Menahan penonton sampai akhir

Pertanyaan dari hook dibayar bertahap: petunjuk pertama sebelum detik 10, setengah jawaban di tengah, jawaban penuh menjelang `KEPROK ATUH!`, lalu benda dari hook kembali di penutup.

- **Sambung babak dengan "tapi" atau "makanya", bukan "lalu".** Kalau urutan dua babak bisa ditukar tanpa terasa, naskahnya masih daftar menu. Pilih tindakan yang menyelesaikan masalah tokoh; menu lain jadi gambar pendukung atau episode lain.
- **Murid menyela karena punya masalah baru.** Ganti "Gampang, ya?" dengan pertanyaan yang mengubah langkah berikutnya, mis. "Kalau aku berubah pikiran, Ketua?" membuka cara berhenti mengikuti.
- **Kebutuhan tokoh berubah sampai akhir.** Arman mulai dari malu soal foto kopi dan selesai dengan foto yang sama dipakai dengan bangga.

| Momen | Contoh baris | Arahan visual |
|---|---|---|
| Masalah | "Fotoku kopi terus, Ketua." | Arman `sad`, cangkir ditahan sesaat |
| Petunjuk | "Coba lihat kata hari ini." | Gufron `point`, kartu Semari membesar |
| Bukti | "Semari itu kemarin." | arti ditahan di layar selama dibaca (`READ`) |
| Keberatan kembali | "Terus, nasib kopiku?" | cangkir dari awal kembali |
| Jawaban | "Jadi latar kartunya!" | foto pindah ke kartu, diberi label contoh |

## 4. Menulis satu baris

1. Satu baris satu ide, umumnya 4 sampai 10 kata. Lewat dari satu tarikan napas berarti dua baris.
2. Kata yang mengejutkan ditaruh paling belakang. "Pantas yang lihat cuma tiga orang!" lucu karena angkanya terakhir. Sesudah punchline jangan menjelaskan, beri ruang untuk ekspresi.
3. Benda dan tindakan mengalahkan kata sifat. "Tertimbun seratus stiker selamat pagi" lebih kuat dari "ramai sekali".
4. Hapus baris yang mengulang informasi sebelumnya. Simpan yang mengubah tindakan atau emosi tokoh.
5. Label UI dieja persis seperti di aplikasi. Kekurangan produk diakui dengan ringan ("isinya masih sedikit"), lalu jadi ajakan.
6. Satu fokus per kata penting: jangan menumpuk pertanyaan, zoom, dan bunyi di kata yang sama.

## 5. Teks di layar

Judul memberi arah, caption mengikuti suara, chip menyimpan jawabannya. Kalau dua di antaranya berbunyi sama, ganti judulnya.

| Ucapan | Judul lemah | Judul lebih kuat |
|---|---|---|
| "Buka Kamus, kartu paling atas itulah kata hari ini." | Buka Kamus | Cek kartu paling atas |
| "Semua kata simpananmu terkumpul di Profil." | Kata simpananmu | Nggak bakal hilang |
| "Usulan ditinjau dulu sebelum tayang." | Usulan ditinjau | Dicek dulu, baru tayang |

## 6. Penutup yang dijawab orang

Pertanyaan terakhir harus bisa dijawab **orang yang belum memasang aplikasi**, dengan satu kata atau satu pilihan. Pertanyaan yang butuh akun membuat sebagian besar penonton diam.

| Kurang memancing | Lebih gampang dijawab |
|---|---|
| "Usulan terakhirmu sudah sampai status apa?" | "Kamu tipe sabar menunggu atau cek tiap jam?" |
| "Kamu masuk papan minggu ini?" | "Kamu tim rajin tiap hari atau tim kebut semalam?" |
| "Kabar apa yang paling kamu tunggu?" | "Kabar baik enaknya datang pagi atau malam?" |

- Dua pilihan harus sama-sama masuk akal, supaya ada yang mau membela. Coba jawab sendiri dalam satu tarikan napas.
- Butuh kosakata: minta satu kata. Butuh cerita: minta satu pengalaman. Jangan memancing data pribadi (alamat, nomor, nama lengkap).
- Ajakannya boleh berganti: "Tulis di komentar!", "Adu di komentar!", "Aku tunggu di komentar!". Semua naskah 14 sampai 34 memakai yang pertama.
- Kata terakhir menyambung ke hook, supaya putaran ulang terasa mulus.

## 7. Cover dan caption unggahan

Ditulis di `narasi.md` episode, bagian "Teks unggahan" (sudah ada di template `new_episode.py`), setelah naskah final. Teks ini tidak dibacakan.

| Bagian | Isi | Contoh 26 |
|---|---|---|
| Cover | 2 sampai 5 kata, kejadian yang benar-benar ada di video | Kopi lagi di status? |
| Baris pertama caption | berdiri sendiri, karena sisanya biasanya terlipat | Status isinya kopi terus? Arman juga. |
| Isi | satu konteks, satu manfaat, memakai kata yang orang cari ("bahasa Sambas", "arti Semari") | Sekarang fotonya sama, tapi ada kata Sambas di atasnya: Semari, artinya kemarin. |
| Pertanyaan | sama maksudnya dengan penutup, beda kalimat | Kalau pakai foto terakhir di galerimu, kata Sambas apa yang cocok? |
| Tagar | 3 sampai 5, yang memang sesuai isi | #Sambas #BahasaSambas #KamusSambas |
| Komentar pertama | jawaban jujur dari akun SambasKu, untuk memulai obrolan | Admin duluan: foto terakhirku genangan depan rumah. Kata Sambas apa yang pas? |

Jangan membuat komentar pura-pura dari orang lain. Kata Sambas yang dipakai di caption dan komentar dicek dulu di kamus SambasKu, jangan ditebak.

## 8. Cek sebelum serah

Jalankan `python3 engine/check_narasi.py --copy videos/NN_slug/narasi.md` (boleh beberapa naskah sekaligus). Bagian COPY menampilkan pembuka, isi tiga detik pertama, pengulangan kata pertama, dan penutup. Itu bahan baca, tanpa skor.

- [ ] Masalahnya terdengar dan terlihat dalam tiga detik, dan kata pertamanya beda dari episode sebelumnya.
- [ ] Tiga calon pembuka dari pola berbeda ada di Brainstorming, dengan alasan pilihan.
- [ ] Alurnya masih bisa diikuti kalau semua nama menu dihapus.
- [ ] Tidak ada dua babak yang bisa ditukar begitu saja.
- [ ] Setiap punchline berakhir di kata yang lucu.
- [ ] Penutup bisa dijawab orang yang belum punya aplikasinya.
- [ ] Setiap klaim punya baris di tabel Fakta.

Mengubah kata berarti mengubah semua versinya: sinkronkan naskah ElevenLabs, jalankan `engine/voicestudio.py`, lalu cek lagi. Kalau Tuan hanya minta alternatif, tulis terpisah dari teks yang dibacakan.

## 9. Belajar dari hasil posting

Kalau Tuan memberi data, cocokkan detik saat retensi turun dengan kata, gambar, dan potongan di detik itu. Bandingkan retensi tiga detik, durasi tonton relatif terhadap panjang video, dan komentar yang benar-benar menjawab pertanyaan. Catat **satu dugaan dan satu perubahan** untuk episode sejenis berikutnya. Beda tayangan saja belum cukup untuk menentukan pemenang. Uji pertama yang layak: pembuka "Ketua, ..." melawan pembuka yang langsung masuk isi.
