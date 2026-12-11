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
bank_soal modul pengelolaan bank soal
otentikasi modul login dengan token akses
ujian  modul pengerjaan soal
penilaian modul penilaian dan rekap nilai
bank_soal.csv data soal ujian
token.txt daftar token akses yang valid
rekap_nilai.csv hasil ujian seluruh mahasiswa
## Tim Pengembang
- Cicih Paramita    (6726600025) - Main python
                                 - Otentikasi python
- Fitri Khaerunnisa (6726600026) - Modul bank soal
                                 - Ujian dan Penilaian
