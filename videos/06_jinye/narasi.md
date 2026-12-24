---
episode: 06_jinye
judul: "Jiku, Jimu, Jinye: tanya arti kata bareng warga"
fitur: Jinye (status, mode Tanya arti, Diskusi)
tanggal: 2026-12-20
durasi_detik: (perkiraan 100, dari 239 kata x 2,4 kata/detik)
jumlah_kata: 239
tempo_kata_per_detik: (isi setelah voice jadi)
audio: (belum)
video: (belum)
backsound: (belum)
status: produksi (ditandai Tuan, 2026-12-24)
---

# Jiku, Jimu, Jinye: tanya arti kata bareng warga

## Naskah
Satu kalimat per baris; baris kosong = jeda antarbabak. Dialog warga dibaca dengan logat Melayu Sambas (é pepet).

Ape sih jambal ye?
Kadang muncul pertanyaan kayak gitu di Jinye biak.
Eits, sebelum dijawab, kenalan dulu sama tiga saudara kembar: jiku, jimu, jinye.
Jiku itu kataku. Di SambasKu, Jiku tempat kamu curhat, maksudnya menulis status.
Jimu itu katamu. Begitu dikirim, SambasKu langsung bilang: Jimu sudah tayang.
Jinye itu katanya. Nah, itu status orang lain yang lagi kamu intip.
Gampangnya: ku untuk aku, mu untuk kamu, nye untuk dia.

Jinye itu tempat berbagi momen.
Tapi jangan serakah ya, kamu cuma bisa buat satu Jiku setiap lima menit.
YAK BAYAK!
Ada juga mode Tanya arti, khusus buat yang penasaran sama kosakata Sambas.

Contohnya Husein.
Dia tulis di Jiku: Nak betanyak, ape ratinye tundun?
Setelah tayang, warga lihat Jinye Husein.
Di bawahnya, Diskusi langsung ramai.
Husein: Nak betanyak, ape ratinye tundun?
Ibnul jawab: Yo bang, sambil menunjukkan gambar
Arman jawab: Ade ajak biak bé.
Ibnul jawab lagi: Carek diperiksa kata bang, adé yé.

Bukan cuma satu orang yang jawab.
Ramai-ramai sampai ketemu arti yang paling pas.
Jawaban arti dari warga masuk antrian voting di Periksa Kata, jadi yang paling pas bisa tercatat di kamus.
Kamu juga bisa buka Jinye orang lain.
Baca dulu, baru balas di Diskusi. Jangan cuma jadi penonton setia.

BETUL APA BETUL?
Jiku pas kamu yang bilang, Jinye pas kamu lihat yang dia bilang, Diskusi tempat kita jawab bareng.

KEPROK ATUH!
Yuk, hidupkan bahasa Sambas bersama SambasKu.
Pernah nanya arti kata lewat Jiku? Kata apa? Tulis di komentar ya!

## Naskah untuk ElevenLabs
Model dengan audio tag, stability Natural, suara narator sama dengan 03 sampai 05. Panduan: `README.md` bagian "Generate voice (ElevenLabs)".

Dialog warga (Husein, Arman, Ibnul Mutaki) ada dua pilihan:
1. **Satu suara:** narator menirukan, pakai tag `[Sambas Malay accent]` per baris dialog (lihat blok di bawah).
2. **Banyak suara (lebih hidup):** pakai fitur dialog ElevenLabs v3 (Text to Dialogue), satu suara per tokoh, logat Melayu Sambas. Narator tetap suara episode sebelumnya.

Dengarkan pengucapan é pepet (bé, adé, yé, ratinye). Kalau dibaca seperti "e" pada "bebek", tulis ulang ejaannya di naskah ElevenLabs saja (mis. "adə") atau buat Pronunciation Dictionary.

```
Mamaguf: [curious] Ape sih jambal ye?
[friendly] Kadang muncul pertanyaan kayak gitu di Jinye biak.
[playfully] Eits, sebelum dijawab, kenalan dulu sama tiga saudara kembar: jiku, jimu, jinye.
[cheerful] Jiku itu kataku. Di SambasKu, Jiku tempat kamu curhat, [laughs] maksudnya menulis status.
[cheerful] Jimu itu katamu. Begitu dikirim, SambasKu langsung bilang: Jimu sudah tayang.
[teasing] Jinye itu katanya. Nah, itu status orang lain yang lagi kamu intip.
[friendly] Gampangnya: KU untuk aku, MU untuk kamu, NYE untuk dia.

[friendly] Jinye itu tempat berbagi momen.
[teasing] Tapi jangan serakah ya, kamu cuma bisa buat SATU Jiku setiap lima menit.

[dramatic] YAK BAYAK!

[excited] Ada juga mode Tanya arti, khusus buat yang penasaran sama kosakata Sambas.

[storytelling] Contohnya Husein.
Dia tulis di Jiku: Nak betanyak, ape ratinye tundun?
Setelah tayang, warga lihat Jinye Husein.
[excited] Di bawahnya, Diskusi langsung ramai.
[Sambas Malay accent] Husein: Nak betanyak, ape ratinye tundun?
[Sambas Malay accent] Ibnul jawab: Yo bang.
[Sambas Malay accent] [laughs] Arman jawab: Ade ajak biak bé.
[Sambas Malay accent] Ibnul Mutaki jawab lagi: Carek diperiksa kata bang, adé yé.

[warmly] Bukan cuma satu orang yang jawab.
Ramai-ramai sampai ketemu arti yang paling pas.
[reassuring] Jawaban arti dari warga masuk antrian voting di Periksa Kata, jadi yang paling pas bisa tercatat di kamus.
[friendly] Kamu juga bisa buka Jinye orang lain.
[playfully] Baca dulu, baru balas di Diskusi. Jangan cuma jadi penonton setia.

[playfully] BETUL APA BETUL?

[cheerful] Jiku pas kamu yang bilang, Jinye pas kamu lihat yang dia bilang, Diskusi tempat kita jawab bareng.

[excited] KEPROK ATUH!

[warmly] Yuk, hidupkan bahasa Sambas bersama SambasKu.
[curious] Pernah nanya arti kata lewat Jiku? Kata apa? [cheerful] Tulis di komentar ya!
```

## Struktur dan visual (rencana)
| # | Kalimat | Beat | Visual yang direncanakan |
|---|---|---|---|
| 1 | Ape sih jambal ye? | Hook | Gelembung tanya besar "Ape sih jambal ye?" + gelembung "?" |
| 2 | Kadang muncul pertanyaan kayak gitu di Jinye biak. | Konteks | Beranda, sorot baris Jinye biak (avatar diblur) |
| 3 | Eits, sebelum dijawab, kenalan dulu sama tiga saudara kembar ... | Transisi | Tiga chibi berjajar, masing-masing pegang chip jiku / jimu / jinye |
| 4-6 | Jiku ... Jimu ... Jinye ... | Kamus mini | Tiga kartu: "Jiku = kataku" (layar tulis Jiku, kata "curhat" dicoret jadi "status"), "Jimu = katamu" (toast "Jimu sudah tayang"), "Jinye = katanya" (Jinye orang lain + ikon teropong "intip") |
| 6b | Gampangnya: ku untuk aku, mu untuk kamu, nye untuk dia. | Jembatan keledai | Akhiran -ku / -mu / -nye menyala kuning di tiga kartu |
| 7 | Jinye itu tempat berbagi momen. | Fitur | Layar Jiku (tulis status) |
| 8 | Tapi jangan serakah ya ... satu Jiku setiap lima menit. | Lelucon | Timer 5:00 "Jeda buat Jinye baru", chip "1 Jiku / 5 menit" |
| 8b | YAK BAYAK! | Seruan | Chip besar "YAK BAYAK!" + chime, presenter reaksi `shock` |
| 9 | Ada juga mode Tanya arti ... | Fitur | Toggle "Tanya arti", hint "Tulis kosakata sambas" |
| 10-13 | Contohnya Husein ... Diskusi langsung ramai. | Contoh | Layar Jiku mode Tanya arti "Nak betanyak, ape ratinye tundun?", lalu detail Jinye |
| 14-17 | Dialog Husein, Ibnul Mutaki, Arman | Dialog | Diskusi: balasan muncul satu per satu, chip nama penjawab |
| 18-20 | Bukan cuma satu orang ... Periksa Kata ... | Nilai | Jaringan avatar warga menuju kartu "tundun", lalu ponsel Periksa Kata |
| 21-22 | Kamu juga bisa buka Jinye orang lain ... penonton setia. | Ajakan | Ketuk Jinye biak, buka Diskusi; lelucon popcorn |
| 23 | BETUL APA BETUL? | Seruan | Chip putih + gelembung "?" |
| 24 | Jiku pas kamu yang bilang ... | Rangkuman | Tiga kartu kamus mini muncul lagi berjajar |
| 25 | KEPROK ATUH! | Seruan | Chip besar + tepuk tangan + confetti |
| 26-27 | Yuk ... Tulis di komentar ya! | CTA | Kartu CTA + kartu ajakan komentar |

## Fakta dan sumbernya
| Klaim | Sumber |
|---|---|
| Layar tulis status berjudul Jiku; profil menampilkan label Jiku | ARB `jinyeCreateTitle`, `jinyeProfileJikuLabel` |
| Setelah kirim muncul "Jimu sudah tayang" | ARB `jinyeCreateSuccess` |
| Baris status warga di Beranda bernama "Jinye biak" | ARB `jinyeCircleHeading` |
| Satu Jinye baru tiap 5 menit (layar "Jeda buat Jinye baru") | ARB `jinyeCreateQuotaHint` |
| Mode "Tanya arti", kalimat pembuka "Nak betanyak, ape ratinye", pratinjau "Sudah ada / Belum ada di kamus" | ARB `jinyeAskMode`, `jinyeAskPrompt`, `jinyeAskPreviewFound`, `jinyeAskPreviewMissing` |
| Balasan ada di Diskusi | ARB `jinyeCommentsTitle` |
| Jawaban arti masuk antrian voting warga, lalu bisa terverifikasi | ARB `jinyeAskAnswerCta`, `jinyeAskAnsweredOnePending`, `jinyeAskAnswerVerified` |

## Catatan revisi dari draf Tuan
- Kalimat Husein di Jiku dan di Diskusi disamakan jadi "ape ratinye tundun?" (draf awal: "tundun dan jambal"), karena mode Tanya arti menanyakan satu kosakata. "Jambal" tetap dipakai di hook pembuka sebagai contoh pertanyaan yang sering muncul.
- Ditambah penjelasan Jiku/Jimu/Jinye sesuai istilah di aplikasi (Jimu = pesan "Jimu sudah tayang"), fitur berbagi momen, batas satu Jiku setiap 5 menit ("jangan serakah") + YAK BAYAK, mode Tanya arti, dan jawaban yang masuk Periksa Kata (menyambung episode 04).
- Dialog warga dibiarkan sesuai draf (bahasa Sambas asli). Arti "tundun" dan "jambal" tidak disebut di naskah; kalau mau dijawab di akhir, isi dari kamus SambasKu.
- Seruan: `YAK BAYAK!` satu kali, sesudah "Tapi jangan serakah" (permintaan Tuan; aturan seruan sesudah TAPI), lalu `BETUL APA BETUL?` dan `KEPROK ATUH!`. Tidak ada JAH GAJAH/MAKOLI (hemat seruan).
- Nama Husein, Arman, dan Ibnul Mutaki tampil di video: pastikan mereka setuju, atau pakai akun contoh. Avatar orang sungguhan diblur.

## Pola yang dipakai
- **Hook bahasa Sambas** di kalimat pertama, lalu "kamus mini" tiga kata (jiku/jimu/jinye) sebagai benang merah, diulang di rangkuman.
- **Nuansa lucu:** "jangan serakah, satu Jiku setiap lima menit" + YAK BAYAK, dialog warga yang jawabannya malah muter ("Yo bang", "Carek diperiksa kata"), "jangan cuma jadi penonton setia".
- **Busur cerita:** pertanyaan -> bedakan istilah -> fitur Jinye -> contoh Husein + Diskusi -> nilai (ramai-ramai, masuk Periksa Kata) -> ajakan -> rangkuman -> CTA.

## Catatan untuk episode berikutnya
- (isi setelah voice dan video jadi)
