# Aplikasi CBT - Sistem Informasi
## Deskripsi
Aplikasi Computer Based Test (CBT) sederhana berbasis konsol untuk mendukung
pelaksanaan ujian pilihan ganda secara digital.
## Fitur Utama
- Pengelolaan bank soal oleh dosen (tambah, lihat, ubah, hapus soal)
- Otentikasi mahasiswa menggunakan kode token akses
- Pengerjaan soal ujian secara interaktif
- Penilaian otomatis dan rekap nilai
## Persyaratan Sistem
- Python 3.10 atau lebih baru
## Cara Menjalankan
1. Pastikan Python 3 telah terpasang
## Cara Menjalankan (lanjutan)
2. Unduh atau salin folder proyek aplikasi_cbt
3. Buka terminal atau Command Prompt pada folder tersebut
4. Jalankan perintah: python main.py
## Struktur Berkas
main.py program utama (menu dosen dan mahasiswa)
bank_soal.csv data soal ujian
token.txt daftar token akses yang valid
rekap_nilai.csv hasil ujian seluruh mahasiswa
Bantuan Alat dan Teknologi

### Bantuan Tambahan

Dalam pengembangan program ini, saya menggunakan bantuan Claude AI untuk membantu memperbaiki kode pada bagian pengerjaan soal esai. Perubahan dilakukan pada struktur percabangan dan indentasi di dalam fungsi `jalankan_sesi_ujian()`, khususnya pada bagian penanganan jawaban esai.

Selain itu, dilakukan penyesuaian pada fungsi `kerjakan_soal_esai()` agar input kosong ketika peserta menekan Enter dapat diproses sebagai jawaban yang dilewati, bukan dianggap sebagai kesalahan. Perubahan tersebut bertujuan agar alur pengerjaan soal esai berjalan sesuai dengan kebutuhan program CBT.

Karena pada  buku panduan halaman Skenario Uji 4.6 terdapat point mengerjakan soal tanpa esai dan bantuan tersebut berguna agar soal esai dapat di skip tanpa mengubah panduan yang lain.
## Tim Pengembang
- Cicih Paramita    (6726600025) - Main python
                                 - Otentikasi python
- Fitri Khaerunnisa (6726600026) - Modul bank soal
                                 - Ujian dan Penilaian
