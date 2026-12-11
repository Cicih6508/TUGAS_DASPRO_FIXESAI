# ====================================================================
# MODUL: bank_soal
# ====================================================================
import csv
import os
from datetime import datetime

# ====================================================================
# 1. KONSTANTA DAN SKEMA BERKAS
# ====================================================================
FOLDER = os.path.dirname(os.path.abspath(__file__))
MAKS_PERCOBAAN = 3

KOLOM = {
    "akun_dosen": ["id_dosen", "nama", "pin"],
    "akun_admin": ["id_admin", "nama", "pin"],
    "bank_soal": ["id_soal", "id_dosen", "jenis", "pertanyaan", "opsi_a", "opsi_b",
                  "opsi_c", "opsi_d", "kunci", "bobot"],
    "pembayaran": ["nim", "nama", "nominal", "kode_bukti", "status", "waktu_konfirmasi"],
    "jawaban_esai": ["token", "nim", "id_soal", "jawaban", "skor", "catatan"],
    "rekap_nilai": ["token", "nim", "nama", "poin_pg", "poin_esai", "total_bobot",
                    "nilai_akhir", "predikat", "status_nilai", "waktu_selesai"],
}

DATA_AWAL = {
    "akun_dosen": [
        {"id_dosen": "D01", "nama": "Bu Rina", "pin": "4821"},
        {"id_dosen": "D02", "nama": "Pak Hadi", "pin": "7390"},
    ],
    "akun_admin": [{"id_admin": "A01", "nama": "Admin Keuangan", "pin": "9001"}],
    "bank_soal": [
        {"id_soal": "1", "id_dosen": "D01", "jenis": "PG",
         "pertanyaan": "Fungsi bawaan Python untuk membaca input dari pengguna?",
         "opsi_a": "print()", "opsi_b": "input()", "opsi_c": "len()", "opsi_d": "int()",
         "kunci": "B", "bobot": "10"},
        {"id_soal": "2", "id_dosen": "D01", "jenis": "PG",
         "pertanyaan": "Tipe data untuk bilangan desimal adalah?",
         "opsi_a": "int", "opsi_b": "str", "opsi_c": "float", "opsi_d": "bool",
         "kunci": "C", "bobot": "10"},
        {"id_soal": "3", "id_dosen": "D01", "jenis": "PG",
         "pertanyaan": "Kata kunci perulangan dengan jumlah iterasi yang diketahui?",
         "opsi_a": "for", "opsi_b": "if", "opsi_c": "def", "opsi_d": "try",
         "kunci": "A", "bobot": "10"},
        {"id_soal": "4", "id_dosen": "D01", "jenis": "ESAI",
         "pertanyaan": "Jelaskan perbedaan perulangan for dan while!",
         "opsi_a": "", "opsi_b": "", "opsi_c": "", "opsi_d": "", "kunci": "", "bobot": "20"},
        {"id_soal": "5", "id_dosen": "D02", "jenis": "PG",
         "pertanyaan": "Struktur data yang menyimpan pasangan kunci dan nilai?",
         "opsi_a": "list", "opsi_b": "tuple", "opsi_c": "dictionary", "opsi_d": "set",
         "kunci": "C", "bobot": "10"},
        {"id_soal": "6", "id_dosen": "D02", "jenis": "PG",
         "pertanyaan": "Modul bawaan Python untuk membaca berkas CSV?",
         "opsi_a": "csv", "opsi_b": "json", "opsi_c": "math", "opsi_d": "random",
         "kunci": "A", "bobot": "10"},
        {"id_soal": "7", "id_dosen": "D02", "jenis": "ESAI",
         "pertanyaan": "Mengapa exception handling penting dalam sebuah program?",
         "opsi_a": "", "opsi_b": "", "opsi_c": "", "opsi_d": "", "kunci": "", "bobot": "20"},
    ],
    "pembayaran": [
        {"nim": "6725301045", "nama": "Ani Puspita", "nominal": "50000", "kode_bukti": "TRX-0001",
         "status": "LUNAS", "waktu_konfirmasi": "2026-11-20 10:00:00"},
        {"nim": "6725301050", "nama": "Dimas", "nominal": "50000", "kode_bukti": "",
         "status": "BELUM", "waktu_konfirmasi": ""},
        {"nim": "6725301051", "nama": "Budi Santoso", "nominal": "50000", "kode_bukti": "TRX-0003",
         "status": "MENUNGGU", "waktu_konfirmasi": "2026-11-28 14:20:00"},
        {"nim": "6725301052", "nama": "Citra Lestari", "nominal": "50000", "kode_bukti": "TRX-0004",
         "status": "DITOLAK", "waktu_konfirmasi": "2026-11-27 09:15:00"},
    ],
    "jawaban_esai": [],
    "rekap_nilai": [],
}


# ====================================================================
# 2. DATA CSV (baca/tulis generik)
# ====================================================================
def path_berkas(nama):
    """Mengembalikan path lengkap berkas CSV untuk nama tabel tertentu."""
    return os.path.join(FOLDER, nama + ".csv")


def baca_csv(nama):
    """Membaca berkas CSV menjadi list of dictionary.

    Mengembalikan list kosong bila berkas belum ada atau rusak, tanpa menghentikan program.
    """
    try:
        with open(path_berkas(nama), "r", newline="", encoding="utf-8-sig") as berkas:
            return [{(k or "").strip(): (v or "").strip() for k, v in baris.items()}
                    for baris in csv.DictReader(berkas)]
    except FileNotFoundError:
        print(f"Berkas {nama}.csv belum ada. Hubungi admin keuangan.")
        return []
    except (csv.Error, UnicodeDecodeError):
        print(f"Berkas {nama}.csv rusak dan tidak dapat dibaca.")
        return []


def tulis_csv(nama, baris_data):
    """Menulis ulang seluruh berkas CSV (mode "w") dari list of dictionary."""
    try:
        with open(path_berkas(nama), "w", newline="", encoding="utf-8") as berkas:
            penulis = csv.DictWriter(berkas, fieldnames=KOLOM[nama])
            penulis.writeheader()
            for baris in baris_data:
                penulis.writerow({kolom: baris.get(kolom, "") for kolom in KOLOM[nama]})
        return True
    except OSError:
        print(f"Gagal menyimpan {nama}.csv. Pastikan berkas tidak sedang dibuka program lain.")
        return False


def siapkan_data_awal():
    """Membuat berkas CSV berisi data contoh fiktif bila berkasnya belum ada atau masih kosong."""
    for nama, isi in DATA_AWAL.items():
        lokasi = path_berkas(nama)
        kosong = True
        if os.path.exists(lokasi):
            with open(lokasi, "r", encoding="utf-8-sig") as berkas:
                kosong = berkas.read().strip() == ""
        if kosong:
            tulis_csv(nama, isi)


def sekarang():
    """Mengembalikan waktu saat ini sebagai teks 'YYYY-MM-DD HH:MM:SS'."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ====================================================================
# 3. INPUT & VALIDASI
# ====================================================================
def baca_angka_bulat(label, minimal, maksimal):
    """Meminta bilangan bulat dalam rentang tertentu sampai input valid."""
    while True:
        teks = input(f"{label} ({minimal}-{maksimal}): ").strip()
        if teks.isdigit() and minimal <= int(teks) <= maksimal:
            return int(teks)
        print(f"Input harus bilangan bulat {minimal} sampai {maksimal}.")


def baca_teks_wajib(label):
    """Meminta teks tidak kosong sampai input valid."""
    while True:
        teks = input(f"{label}: ").strip()
        if teks:
            return teks
        print("Input tidak boleh kosong.")


def valid_nim(nim):
    """True bila NIM terdiri dari tepat 10 digit angka."""
    return len(nim) == 10 and nim.isdigit()


def valid_token(token):
    """True bila token hanya huruf/angka sepanjang 6-10 karakter."""
    return token.isalnum() and token.isascii() and 6 <= len(token) <= 10


def valid_bobot(teks):
    """True bila bobot adalah bilangan bulat 1-100."""
    return teks.isdigit() and 1 <= int(teks) <= 100


def garis(judul):
    """Mencetak judul bagian."""
    print(f"\n=== {judul} ===")


# ====================================================================
# 4. BANK SOAL (CRUD khusus soal milik dosen)
# ====================================================================
def muat_bank_soal():
    """Memuat seluruh bank soal sebagai list of dictionary."""
    return baca_csv("bank_soal")


def simpan_bank_soal(bank_soal):
    """Menyimpan bank soal ke bank_soal.csv."""
    return tulis_csv("bank_soal", bank_soal)


def buat_id_soal_baru(bank_soal):
    """Membuat id_soal baru = ID terbesar + 1 (tidak bentrok walau ada soal dihapus)."""
    if len(bank_soal) == 0:
        return 1
    return max(int(soal["id_soal"]) for soal in bank_soal) + 1


def soal_milik_dosen(bank_soal, id_dosen):
    """Mengembalikan hanya soal yang dibuat oleh dosen tertentu."""
    return [soal for soal in bank_soal if soal["id_dosen"] == id_dosen]


def cari_soal_milik(bank_soal, id_dosen, id_soal):
    """Mencari satu soal berdasarkan ID, hanya di antara soal milik dosen. None bila tidak ada."""
    for soal in soal_milik_dosen(bank_soal, id_dosen):
        if soal["id_soal"] == id_soal:
            return soal
    return None


def tampilkan_semua_soal(bank_soal, id_dosen):
    """Menampilkan semua soal milik dosen."""
    daftar = soal_milik_dosen(bank_soal, id_dosen)
    garis(f"Soal milik {id_dosen} ({len(daftar)})")
    if not daftar:
        print("Belum ada soal.")
    for soal in daftar:
        kunci = soal["kunci"] or "-"
        print(f"[{soal['id_soal']}] ({soal['jenis']}, bobot {soal['bobot']}, kunci {kunci}) {soal['pertanyaan']}")
        if soal["jenis"] == "PG":
            for huruf in "abcd":
                print(f"     {huruf.upper()}. {soal['opsi_' + huruf]}")


def baca_isi_soal(soal):
    """Meminta data soal (jenis, pertanyaan, opsi, kunci, bobot) dan mengisinya ke dictionary soal."""
    while True:
        jenis = input("Jenis soal (PG/ESAI): ").strip().upper()
        if jenis in ("PG", "ESAI"):
            break
        print("Jenis harus PG atau ESAI.")
    soal["jenis"] = jenis
    soal["pertanyaan"] = baca_teks_wajib("Pertanyaan")
    if jenis == "PG":
        for huruf in "abcd":
            soal["opsi_" + huruf] = baca_teks_wajib(f"Opsi {huruf.upper()}")
        while True:
            kunci = input("Kunci jawaban (A/B/C/D): ").strip().upper()
            if kunci in ("A", "B", "C", "D"):
                break
            print("Kunci harus A, B, C, atau D.")
        soal["kunci"] = kunci
    else:
        for huruf in "abcd":
            soal["opsi_" + huruf] = ""
        soal["kunci"] = ""
    while True:
        bobot = input("Bobot (1-100): ").strip()
        if valid_bobot(bobot):
            break
        print("Bobot harus bilangan bulat 1-100.")
    soal["bobot"] = str(int(bobot))
    return soal


def tambah_soal(bank_soal, id_dosen):
    """Menambah soal baru milik dosen yang sedang login lalu menyimpannya."""
    soal = {"id_soal": str(buat_id_soal_baru(bank_soal)), "id_dosen": id_dosen}
    baca_isi_soal(soal)
    bank_soal.append(soal)
    if simpan_bank_soal(bank_soal):
        print(f"Soal #{soal['id_soal']} tersimpan.")


def ubah_soal(bank_soal, id_dosen):
    """Mengubah soal milik dosen yang sedang login. Soal dosen lain tidak dapat disentuh."""
    id_soal = input("ID soal yang diubah: ").strip()
    soal = cari_soal_milik(bank_soal, id_dosen, id_soal)
    if soal is None:
        print("Soal tidak ditemukan.")
        return
    baca_isi_soal(soal)
    if simpan_bank_soal(bank_soal):
        print("Soal diperbarui.")


def hapus_soal(bank_soal, id_dosen):
    """Menghapus soal milik dosen yang sedang login setelah konfirmasi."""
    id_soal = input("ID soal yang dihapus: ").strip()
    soal = cari_soal_milik(bank_soal, id_dosen, id_soal)
    if soal is None:
        print("Soal tidak ditemukan.")
        return
    if input(f"Hapus soal #{id_soal}? (y/n): ").strip().lower() == "y":
        bank_soal.remove(soal)
        if simpan_bank_soal(bank_soal):
            print("Soal dihapus.")


# ====================================================================
# MODUL: otentikasi
# ====================================================================


# ====================================================================
# 1. AKUN & LOGIN
# ====================================================================
def muat_akun_dosen():
    """Memuat akun dosen menjadi dictionary dengan kunci id_dosen."""
    return {baris["id_dosen"]: baris for baris in baca_csv("akun_dosen")}


def muat_akun_admin():
    """Memuat akun admin menjadi dictionary dengan kunci id_admin."""
    return {baris["id_admin"]: baris for baris in baca_csv("akun_admin")}


def login_dengan_pin(daftar_akun, kunci_id, maksimal_percobaan=MAKS_PERCOBAAN):
    """Login ID + PIN dengan batas percobaan. Mengembalikan ID bila berhasil, None bila gagal."""
    percobaan = 0
    while percobaan < maksimal_percobaan:
        id_akun = input("ID: ").strip().upper()
        pin = input("PIN: ").strip()
        if id_akun in daftar_akun and daftar_akun[id_akun]["pin"] == pin:
            print(f"Selamat datang, {daftar_akun[id_akun]['nama']}.")
            return id_akun
        percobaan += 1
        print(f"ID atau PIN salah. Sisa percobaan: {maksimal_percobaan - percobaan}")
    print("Akses ditolak.")
    return None


def login_dosen(daftar_dosen, maksimal_percobaan=MAKS_PERCOBAAN):
    """Login dosen dengan ID dan PIN, maksimal 3 kali percobaan."""
    return login_dengan_pin(daftar_dosen, "id_dosen", maksimal_percobaan)


# ====================================================================
# 2. TOKEN AKSES UJIAN (token.txt)
#    Format per baris: TOKEN|ID_DOSEN|NAMA UJIAN|STATUS
# ====================================================================
BERKAS_TOKEN = os.path.join(FOLDER, "token.txt")

TOKEN_AWAL = [
    {"token": "DPUTS01", "id_dosen": "D01", "nama_ujian": "UTS Dasar Pemrograman", "status": "AKTIF"},
    {"token": "DPQUIZ2", "id_dosen": "D02", "nama_ujian": "Kuis Struktur Data", "status": "AKTIF"},
]


def muat_ujian():
    """Memuat daftar token ujian dari token.txt (list of dictionary)."""
    hasil = []
    try:
        with open(BERKAS_TOKEN, "r", encoding="utf-8-sig") as berkas:
            for baris in berkas:
                bagian = [b.strip() for b in baris.strip().split("|")]
                if len(bagian) == 4 and bagian[0]:
                    hasil.append({"token": bagian[0].upper(), "id_dosen": bagian[1],
                                  "nama_ujian": bagian[2], "status": bagian[3].upper()})
    except FileNotFoundError:
        print("Berkas token.txt belum ada.")
    except UnicodeDecodeError:
        print("Berkas token.txt rusak dan tidak dapat dibaca.")
    return hasil


def simpan_ujian(daftar_ujian):
    """Menyimpan daftar token ujian ke token.txt."""
    try:
        with open(BERKAS_TOKEN, "w", encoding="utf-8") as berkas:
            for u in daftar_ujian:
                berkas.write(f"{u['token']}|{u['id_dosen']}|{u['nama_ujian']}|{u['status']}\n")
        return True
    except OSError:
        print("Gagal menyimpan token.txt. Pastikan berkas tidak sedang dibuka program lain.")
        return False


def siapkan_token_awal():
    """Membuat token.txt berisi token contoh bila berkas belum ada atau kosong."""
    kosong = True
    if os.path.exists(BERKAS_TOKEN):
        with open(BERKAS_TOKEN, "r", encoding="utf-8-sig") as berkas:
            kosong = berkas.read().strip() == ""
    if kosong:
        simpan_ujian(TOKEN_AWAL)


def buat_token_ujian(daftar_ujian, id_dosen):
    """Membuat token ujian baru (huruf kapital, unik) untuk soal milik dosen."""
    if not soal_milik_dosen(muat_bank_soal(), id_dosen):
        print("Buat minimal satu soal terlebih dahulu.")
        return
    nama = baca_teks_wajib("Nama ujian").replace("|", "-")
    token = input("Token (huruf/angka, 6-10 karakter): ").strip().upper()
    if not valid_token(token):
        print("Token hanya huruf/angka, 6-10 karakter.")
        return
    if any(u["token"] == token for u in daftar_ujian):
        print("Token sudah ada.")
        return
    daftar_ujian.append({"token": token, "id_dosen": id_dosen, "nama_ujian": nama, "status": "AKTIF"})
    if simpan_ujian(daftar_ujian):
        print(f"Token {token} dibuat dan berstatus AKTIF.")


def ubah_status_ujian(daftar_ujian, id_dosen):
    """Mengaktifkan atau menonaktifkan token milik dosen yang sedang login."""
    milik = [u for u in daftar_ujian if u["id_dosen"] == id_dosen]
    if not milik:
        print("Anda belum punya token ujian.")
        return
    for u in milik:
        print(f"- {u['token']} | {u['nama_ujian']} | {u['status']}")
    token = input("Token yang diubah statusnya: ").strip().upper()
    for u in milik:
        if u["token"] == token:
            u["status"] = "NONAKTIF" if u["status"] == "AKTIF" else "AKTIF"
            if simpan_ujian(daftar_ujian):
                print(f"Status {token} sekarang {u['status']}.")
            return
    print("Token tidak ditemukan.")


def muat_token_valid(daftar_ujian, token):
    """Mengembalikan data ujian bila token ada dan AKTIF, None bila tidak."""
    for u in daftar_ujian:
        if u["token"] == token and u["status"] == "AKTIF":
            return u
    return None


def validasi_token(daftar_ujian, maksimal_percobaan=MAKS_PERCOBAAN):
    """Meminta token ujian (maksimal 3 kali). Mengembalikan data ujian atau None."""
    percobaan = 0
    while percobaan < maksimal_percobaan:
        token = input("Token ujian: ").strip().upper()
        ujian = muat_token_valid(daftar_ujian, token)
        if ujian is not None:
            return ujian
        percobaan += 1
        print(f"Token tidak valid atau ujian ditutup. Sisa percobaan: {maksimal_percobaan - percobaan}")
    print("Akses ditolak. Sesi ujian tidak dimulai.")
    return None


# ====================================================================
# 3. PEMBAYARAN (syarat akses ujian)
# ====================================================================
def muat_pembayaran():
    """Memuat data pembayaran menjadi dictionary dengan kunci NIM."""
    return {baris["nim"]: baris for baris in baca_csv("pembayaran")}


def simpan_pembayaran(data_bayar):
    """Menyimpan dictionary pembayaran ke pembayaran.csv."""
    return tulis_csv("pembayaran", list(data_bayar.values()))


def daftarkan_peserta(data_bayar):
    """Admin mendaftarkan peserta: validasi NIM, nama, nominal; status awal BELUM."""
    nim = input("NIM (10 digit): ").strip()
    if not valid_nim(nim):
        print("NIM harus 10 digit angka.")
        return
    if nim in data_bayar:
        print("NIM sudah terdaftar.")
        return
    nama = baca_teks_wajib("Nama")
    nominal = input("Nominal (angka): ").strip()
    if not nominal.isdigit() or int(nominal) <= 0:
        print("Nominal harus angka positif.")
        return
    data_bayar[nim] = {"nim": nim, "nama": nama, "nominal": nominal, "kode_bukti": "",
                       "status": "BELUM", "waktu_konfirmasi": ""}
    if simpan_pembayaran(data_bayar):
        print("Peserta didaftarkan dengan status BELUM.")


def konfirmasi_pembayaran(data_bayar, nim):
    """Mahasiswa mengirim kode bukti fiktif; status menjadi MENUNGGU dan waktu dicatat."""
    data = data_bayar[nim]
    status = data["status"].strip().upper()
    if status == "LUNAS":
        print("Pembayaran Anda sudah LUNAS.")
        return
    if status == "MENUNGGU":
        print("Konfirmasi sedang diverifikasi admin.")
        return
    kode = input("Kode bukti bayar (fiktif, mis. TRX-0002): ").strip().upper()
    if not kode:
        print("Kode bukti tidak boleh kosong.")
        return
    if len(kode) > 20 or not kode.replace("-", "").isalnum() or kode.isdigit():
        print("Gunakan kode fiktif seperti TRX-0002, bukan nomor rekening atau kartu.")
        return
    data["kode_bukti"] = kode
    data["status"] = "MENUNGGU"
    data["waktu_konfirmasi"] = sekarang()
    if simpan_pembayaran(data_bayar):
        print("Konfirmasi terkirim. Menunggu verifikasi admin.")


def verifikasi_pembayaran(data_bayar):
    """Admin memverifikasi pembayaran berstatus MENUNGGU menjadi LUNAS atau DITOLAK."""
    menunggu = [d for d in data_bayar.values() if d["status"] == "MENUNGGU"]
    if not menunggu:
        print("Tidak ada pembayaran yang menunggu verifikasi.")
        return
    for d in menunggu:
        print(f"- {d['nim']} | {d['nama']} | {d['kode_bukti']} | {d['waktu_konfirmasi']}")
    nim = input("NIM yang diverifikasi: ").strip()
    if nim not in data_bayar or data_bayar[nim]["status"] != "MENUNGGU":
        print("NIM tidak ada dalam daftar menunggu.")
        return
    pilihan = input("1. LUNAS  2. DITOLAK : ").strip()
    if pilihan not in ("1", "2"):
        print("Pilihan tidak valid.")
        return
    data_bayar[nim]["status"] = "LUNAS" if pilihan == "1" else "DITOLAK"
    if simpan_pembayaran(data_bayar):
        print(f"Status {data_bayar[nim]['nama']}: {data_bayar[nim]['status']}")


def cek_izin_ujian(nim, data_bayar):
    """Mengembalikan (boleh, pesan). Hanya status LUNAS yang boleh mengerjakan ujian."""
    if nim not in data_bayar:
        return False, "NIM belum terdaftar. Hubungi admin keuangan."
    status = data_bayar[nim]["status"].strip().upper()
    if status == "LUNAS":
        return True, "Pembayaran terverifikasi. Silakan lanjut ke token ujian."
    if status == "MENUNGGU":
        return False, "Konfirmasi pembayaran Anda sedang diverifikasi admin."
    if status == "DITOLAK":
        return False, "Bukti pembayaran ditolak. Silakan konfirmasi ulang."
    return False, "Anda belum membayar biaya ujian."


def tampilkan_data_pembayaran(data_bayar):
    """Admin melihat seluruh data pembayaran."""
    garis("Data pembayaran")
    for d in data_bayar.values():
        print(f"{d['nim']} | {d['nama']:<15} | Rp{d['nominal']:>7} | {d['kode_bukti'] or '-':<9} | {d['status']:<8} | {d['waktu_konfirmasi'] or '-'}")


# ====================================================================
# MODUL: penilaian
# ====================================================================
def tentukan_predikat(nilai):
    """Mengubah nilai 0-100 menjadi predikat."""
    if nilai >= 85:
        return "Sangat Baik"
    if nilai >= 70:
        return "Baik"
    if nilai >= 60:
        return "Cukup"
    return "Perlu Perbaikan"


def hitung_nilai_akhir(poin_pg, poin_esai, total_bobot):
    """Menggabungkan poin PG dan esai menjadi nilai 0-100 (aman dari pembagian nol)."""
    return (poin_pg + poin_esai) / total_bobot * 100 if total_bobot > 0 else 0


def hitung_poin_pg(soal_ujian, jawaban):
    """Menjumlahkan bobot soal PG yang dijawab benar. jawaban: {id_soal: huruf}."""
    poin = 0
    for soal in soal_ujian:
        if soal["jenis"] == "PG" and jawaban.get(soal["id_soal"]) == soal["kunci"]:
            poin += int(soal["bobot"])
    return poin


def simpan_jawaban_esai(token, nim, id_soal, jawaban):
    """Menambahkan satu jawaban esai (skor kosong) ke jawaban_esai.csv."""
    semua = baca_csv("jawaban_esai")
    semua.append({"token": token, "nim": nim, "id_soal": id_soal,
                  "jawaban": jawaban, "skor": "", "catatan": ""})
    tulis_csv("jawaban_esai", semua)


def daftar_esai_belum_dinilai(id_dosen):
    """Mengembalikan jawaban esai belum dinilai, hanya dari token ujian milik dosen itu."""
    token_milik = {u["token"] for u in muat_ujian() if u["id_dosen"] == id_dosen}
    return [j for j in baca_csv("jawaban_esai") if j["token"] in token_milik and j["skor"] == ""]


def baca_skor_esai(bobot):
    """Meminta dosen memasukkan skor esai bilangan bulat 0 sampai bobot soal."""
    while True:
        teks = input(f"Skor (0-{bobot}): ").strip()
        if teks.isdigit() and 0 <= int(teks) <= bobot:
            return int(teks)
        print(f"Skor harus bilangan bulat dari 0 sampai {bobot}.")


def perbarui_rekap(token, nim):
    """Bila semua esai satu mahasiswa pada satu token sudah dinilai, hitung ulang rekap menjadi FINAL.

    Rekap dibaca seluruhnya lalu ditulis ulang (mode "w") agar tidak ada baris ganda atau tertimpa.
    Mengembalikan True bila rekap menjadi FINAL.
    """
    esai = [j for j in baca_csv("jawaban_esai") if j["token"] == token and j["nim"] == nim]
    if any(j["skor"] == "" for j in esai):
        return False
    rekap = baca_csv("rekap_nilai")
    for baris in rekap:
        if baris["token"] == token and baris["nim"] == nim:
            poin_esai = sum(int(j["skor"]) for j in esai)
            nilai = hitung_nilai_akhir(int(baris["poin_pg"]), poin_esai, int(baris["total_bobot"]))
            baris["poin_esai"] = str(poin_esai)
            baris["nilai_akhir"] = f"{nilai:.2f}"
            baris["predikat"] = tentukan_predikat(nilai)
            baris["status_nilai"] = "FINAL"
            tulis_csv("rekap_nilai", rekap)
            return True
    return False


def beri_nilai_esai(id_dosen):
    """Dosen menilai jawaban esai satu per satu. Identitas mahasiswa disembunyikan."""
    belum = daftar_esai_belum_dinilai(id_dosen)
    if not belum:
        print("Tidak ada jawaban esai yang menunggu koreksi.")
        return
    bank = {s["id_soal"]: s for s in muat_bank_soal()}
    peserta = {}
    for j in baca_csv("jawaban_esai"):
        peserta.setdefault((j["token"], j["nim"]), len(peserta) + 1)
    print(f"Ada {len(belum)} jawaban esai belum dinilai (nama dan NIM disembunyikan).")
    for j in belum:
        soal = bank.get(j["id_soal"])
        if soal is None:
            continue
        garis(f"Peserta {peserta[(j['token'], j['nim'])]} | token {j['token']} | soal #{j['id_soal']}")
        print("Pertanyaan:", soal["pertanyaan"])
        print("Jawaban   :", j["jawaban"])
        skor = baca_skor_esai(int(soal["bobot"]))
        catatan = input("Catatan singkat (boleh kosong): ").strip()
        semua = baca_csv("jawaban_esai")
        for baris in semua:
            if (baris["token"], baris["nim"], baris["id_soal"]) == (j["token"], j["nim"], j["id_soal"]):
                baris["skor"] = str(skor)
                baris["catatan"] = catatan
        tulis_csv("jawaban_esai", semua)
        if perbarui_rekap(j["token"], j["nim"]):
            print("Semua esai peserta ini sudah dinilai. Nilai akhir FINAL.")


def lihat_nilai_mahasiswa(nim):
    """Mahasiswa melihat nilai: FINAL tampil lengkap, selain itu hanya skor PG sementara."""
    rekap = [r for r in baca_csv("rekap_nilai") if r["nim"] == nim]
    if not rekap:
        print("Belum ada ujian yang dikerjakan.")
        return
    nama_ujian = {u["token"]: u["nama_ujian"] for u in muat_ujian()}
    for r in rekap:
        garis(nama_ujian.get(r["token"], r["token"]))
        if r["status_nilai"] != "FINAL":
            print(f"Skor PG sementara: {r['poin_pg']}")
            print("Nilai esai sedang dikoreksi dosen.")
            continue
        print(f"Nilai akhir : {float(r['nilai_akhir']):.2f}".replace(".", ","))
        print(f"Predikat    : {r['predikat']}")
        print(f"Poin PG/esai: {r['poin_pg']} / {r['poin_esai']} dari {r['total_bobot']}")
        for j in baca_csv("jawaban_esai"):
            if j["token"] == r["token"] and j["nim"] == nim and j["catatan"]:
                print("Catatan dosen:", j["catatan"])


def tampilkan_statistik_kelas(id_dosen):
    """Statistik kelas dari rekap berstatus FINAL pada token milik dosen."""
    token_milik = {u["token"] for u in muat_ujian() if u["id_dosen"] == id_dosen}
    semua = [r for r in baca_csv("rekap_nilai") if r["token"] in token_milik]
    final = [r for r in semua if r["status_nilai"] == "FINAL"]
    garis("Statistik kelas")
    print(f"Peserta total: {len(semua)} | nilai FINAL: {len(final)}")
    if not final:
        print("Belum ada nilai FINAL.")
        return
    nilai = [float(r["nilai_akhir"]) for r in final]
    print(f"Rata-rata: {sum(nilai) / len(nilai):.2f} | Tertinggi: {max(nilai):.2f} | Terendah: {min(nilai):.2f}")
    for predikat in ("Sangat Baik", "Baik", "Cukup", "Perlu Perbaikan"):
        print(f"  {predikat:<16}: {sum(1 for r in final if r['predikat'] == predikat)}")
    for r in semua:
        nilai_txt = r["nilai_akhir"] or "-"
        print(f"  {r['nim']} {r['nama']:<15} {r['status_nilai']:<17} {nilai_txt}")


# ====================================================================
# MODUL: ujian
# ====================================================================
def kerjakan_soal_pg(soal):
    """Menampilkan soal PG dan meminta jawaban A-D. Mengembalikan huruf atau '' bila dilewati."""
    for huruf in "abcd":
        print(f"  {huruf.upper()}. {soal['opsi_' + huruf]}")
    while True:
        jawab = input("Jawaban (A/B/C/D, Enter untuk lewati): ").strip().upper()
        if jawab in ("", "A", "B", "C", "D"):
            return jawab
        print("Pilih A, B, C, atau D.")



def kerjakan_soal_esai(soal):
    """Meminta jawaban esai atau melewati soal dengan Enter."""
    return input("Jawaban esai (Enter untuk lewati): ").strip()


def jalankan_sesi_ujian(nim, nama, ujian):
    """Menjalankan satu sesi ujian: soal satu per satu, simpan esai, hitung PG, simpan rekap."""
    rekap = baca_csv("rekap_nilai")

    if any(r["token"] == ujian["token"] and r["nim"] == nim for r in rekap):
        print("Anda sudah mengerjakan ujian dengan token ini.")
        return

    soal_ujian = soal_milik_dosen(muat_bank_soal(), ujian["id_dosen"])

    if not soal_ujian:
        print("Ujian belum memiliki soal. Hubungi dosen.")
        return

    garis(ujian["nama_ujian"])
    jawaban_pg, jawaban_esai, total_bobot = {}, {}, 0

    for nomor, soal in enumerate(soal_ujian, start=1):
        total_bobot += int(soal["bobot"])

        print(f"\nSoal {nomor}/{len(soal_ujian)} ({soal['jenis']}, bobot {soal['bobot']})")
        print(soal["pertanyaan"])

        if soal["jenis"] == "PG":
            jawaban_pg[soal["id_soal"]] = kerjakan_soal_pg(soal)

        elif soal["jenis"] == "ESAI":
            jawaban = kerjakan_soal_esai(soal)

            if jawaban:
                jawaban_esai[soal["id_soal"]] = jawaban
            else:
                print("Soal esai dilewati.")

    poin_pg = hitung_poin_pg(soal_ujian, jawaban_pg)

    for id_soal, teks in jawaban_esai.items():
        simpan_jawaban_esai(ujian["token"], nim, id_soal, teks)

    baris = {
        "token": ujian["token"],
        "nim": nim,
        "nama": nama,
        "poin_pg": str(poin_pg),
        "poin_esai": "",
        "total_bobot": str(total_bobot),
        "nilai_akhir": "",
        "predikat": "",
        "status_nilai": "MENUNGGU KOREKSI",
        "waktu_selesai": sekarang()
    }

    if not jawaban_esai:
        nilai = hitung_nilai_akhir(poin_pg, 0, total_bobot)
        baris.update(
            poin_esai="0",
            nilai_akhir=f"{nilai:.2f}",
            predikat=tentukan_predikat(nilai),
            status_nilai="FINAL"
        )

    rekap.append(baris)
    tulis_csv("rekap_nilai", rekap)

    garis("Ujian selesai")

    if baris["status_nilai"] == "FINAL":
        print(f"Nilai akhir: {baris['nilai_akhir']} ({baris['predikat']})")
    else:
        print(f"Skor PG sementara: {poin_pg}")
        print("Nilai esai sedang dikoreksi dosen.")

   
def kerjakan_soal_esai(soal):
    """Meminta jawaban esai atau melewati soal dengan Enter."""
    return input("Jawaban esai (Enter untuk lewati): ").strip()
 


    poin_pg = hitung_poin_pg(soal_ujian, jawaban_pg)
    for id_soal, teks in jawaban_esai.items():
        simpan_jawaban_esai(ujian["token"], nim, id_soal, teks)
    baris = {"token": ujian["token"], "nim": nim, "nama": nama, "poin_pg": str(poin_pg),
             "poin_esai": "", "total_bobot": str(total_bobot), "nilai_akhir": "",
             "predikat": "", "status_nilai": "MENUNGGU KOREKSI", "waktu_selesai": sekarang()}
    if not jawaban_esai:
        nilai = hitung_nilai_akhir(poin_pg, 0, total_bobot)
        baris.update(poin_esai="0", nilai_akhir=f"{nilai:.2f}",
                     predikat=tentukan_predikat(nilai), status_nilai="FINAL")
    rekap.append(baris)
    tulis_csv("rekap_nilai", rekap)
    garis("Ujian selesai")
    if baris["status_nilai"] == "FINAL":
        print(f"Nilai akhir: {baris['nilai_akhir']} ({baris['predikat']})")
    else:
        print(f"Skor PG sementara: {poin_pg}")
        print("Nilai esai sedang dikoreksi dosen.")


# ====================================================================
# MODUL: main
# ====================================================================
def menu_mahasiswa():
    """Menu mahasiswa: konfirmasi pembayaran, mulai ujian, lihat nilai."""
    nim = input("Masukkan NIM (10 digit): ").strip()
    if not valid_nim(nim):
        print("NIM harus 10 digit angka.")
        return
    data_bayar = muat_pembayaran()
    if nim not in data_bayar:
        print("NIM belum terdaftar. Hubungi admin keuangan.")
        return
    nama = data_bayar[nim]["nama"]
    pilihan = ""
    while pilihan != "4":
        data_bayar = muat_pembayaran()
        garis(f"Menu Mahasiswa ({nama}) | status bayar: {data_bayar[nim]['status']}")
        print("1. Konfirmasi pembayaran\n2. Mulai ujian\n3. Lihat nilai\n4. Kembali")
        pilihan = input("Pilih: ").strip()
        if pilihan == "1":
            konfirmasi_pembayaran(data_bayar, nim)
        elif pilihan == "2":
            boleh, pesan = cek_izin_ujian(nim, data_bayar)
            print(pesan)
            if not boleh:
                continue
            ujian = validasi_token(muat_ujian())
            if ujian is not None:
                jalankan_sesi_ujian(nim, nama, ujian)
        elif pilihan == "3":
            lihat_nilai_mahasiswa(nim)
        elif pilihan != "4":
            print("Pilihan tidak valid.")


def menu_dosen():
    """Menu dosen setelah login: kelola soal, token, koreksi esai, statistik."""
    garis("Login Dosen")
    id_dosen = login_dosen(muat_akun_dosen())
    if id_dosen is None:
        return
    nama = muat_akun_dosen()[id_dosen]["nama"]
    pilihan = ""
    while pilihan != "9":
        garis(f"Menu Dosen ({nama})")
        print("1. Tambah soal\n2. Lihat soal saya\n3. Ubah soal\n4. Hapus soal\n5. Buat token ujian\n"
              "6. Aktifkan/nonaktifkan ujian\n7. Koreksi jawaban esai\n8. Statistik kelas\n9. Simpan dan keluar")
        pilihan = input("Pilih: ").strip()
        bank = muat_bank_soal()
        if pilihan == "1":
            tambah_soal(bank, id_dosen)
        elif pilihan == "2":
            tampilkan_semua_soal(bank, id_dosen)
        elif pilihan == "3":
            ubah_soal(bank, id_dosen)
        elif pilihan == "4":
            hapus_soal(bank, id_dosen)
        elif pilihan == "5":
            buat_token_ujian(muat_ujian(), id_dosen)
        elif pilihan == "6":
            ubah_status_ujian(muat_ujian(), id_dosen)
        elif pilihan == "7":
            beri_nilai_esai(id_dosen)
        elif pilihan == "8":
            tampilkan_statistik_kelas(id_dosen)
        elif pilihan != "9":
            print("Pilihan tidak valid.")
    print("Data tersimpan. Sampai jumpa.")


def menu_admin():
    """Menu admin keuangan (dilindungi PIN): daftar peserta, lihat data, verifikasi."""
    garis("Login Admin Keuangan")
    id_admin = login_dengan_pin(muat_akun_admin(), "id_admin")
    if id_admin is None:
        return
    pilihan = ""
    while pilihan != "4":
        garis("Menu Admin Keuangan")
        print("1. Daftarkan peserta\n2. Lihat data pembayaran\n3. Verifikasi pembayaran\n4. Kembali")
        pilihan = input("Pilih: ").strip()
        data_bayar = muat_pembayaran()
        if pilihan == "1":
            daftarkan_peserta(data_bayar)
        elif pilihan == "2":
            tampilkan_data_pembayaran(data_bayar)
        elif pilihan == "3":
            verifikasi_pembayaran(data_bayar)
        elif pilihan != "4":
            print("Pilihan tidak valid.")


def menu_utama():
    """Menu utama CBT-AI: mengarahkan pengguna ke menu sesuai perannya."""
    siapkan_data_awal()
    siapkan_token_awal()
    pilihan = ""
    while pilihan != "4":
        print("\n=== CBT-AI ===")
        print("1. Mahasiswa")
        print("2. Dosen")
        print("3. Admin Keuangan")
        print("4. Keluar")
        pilihan = input("Pilih peran: ").strip()
        if pilihan == "1":
            menu_mahasiswa()
        elif pilihan == "2":
            menu_dosen()
        elif pilihan == "3":
            menu_admin()
        elif pilihan != "4":
            print("Pilihan tidak valid.")
    print("Terima kasih telah memakai CBT-AI.")


def jalankan_aplikasi():
    """Titik masuk program; menangkap Ctrl+C / EOF agar keluar dengan rapi."""
    try:
        menu_utama()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")


if __name__ == "__main__":
    jalankan_aplikasi()