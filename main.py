# File utama main.py untuk menjalankan aplikasi berbasis terminal (CLI).
# File ini menggabungkan modul soal, materi, dan analisis yang sudah dipisah.

import os
import pandas as pd

from soal import (
    PILIHAN_DASS, SOAL_STRES, SOAL_CEMAS, SOAL_DEPRESI, SOAL_TIDUR,
    cek_stres, cek_cemas, cek_depresi, cek_tidur,
)
from materi import INFO_STRES, INFO_DASS42, INFO_PSQI, KENAPA_HARUS_TES
from analisis import cek_kemiripan_jurnal, ambil_saran_stres, ambil_saran_tidur, simpan_riwayat


def garis(panjang=65):
    print("=" * panjang)


def tampilkan_pengenalan():
    """Menampilkan materi pengenalan dan ringkasan 3 jurnal referensi."""
    garis()
    print("PENGENALAN & 3 JURNAL REFERENSI")
    garis()
    print(f"\n[Apa itu Stres Akademik?]\n{INFO_STRES}")
    print(f"\n[Kenapa Harus Deteksi Dini?]\n{KENAPA_HARUS_TES}")
    print(f"\n[Apa itu Kuesioner DASS-42?]\n{INFO_DASS42}")
    print(f"\n[Apa itu Kuesioner PSQI?]\n{INFO_PSQI}\n")

    if os.path.exists("referensi_jurnal.csv"):
        df_jurnal = pd.read_csv("referensi_jurnal.csv")
        print("[Ringkasan 3 Jurnal Ilmiah]")
        print(df_jurnal.to_string(index=False))
    else:
        print("File referensi_jurnal.csv tidak ditemukan.")
    print()


def minta_nama():
    """Meminta input nama/inisial yang tidak kosong serta aman untuk CSV."""
    while True:
        nama_bersih = input("Nama / Inisial (contoh: Mhs_01): ").strip()
        if nama_bersih:
            if nama_bersih[0] in ["=", "+", "-", "@"]:
                nama_bersih = "'" + nama_bersih
            return nama_bersih
        print("Nama tidak boleh kosong. Silakan isi lagi.")


def minta_gender():
    """Meminta pilihan jenis kelamin (1: Laki-laki, 2: Perempuan)."""
    while True:
        pilih = input("Jenis Kelamin [1 = Laki-laki, 2 = Perempuan]: ").strip()
        if pilih == "1":
            return "Laki-laki"
        if pilih == "2":
            return "Perempuan"
        print("Pilihan tidak valid. Masukkan 1 atau 2.")


def minta_umur():
    """Meminta input umur antara 17 sampai 35 tahun (default 21 jika kosong)."""
    while True:
        teks = input("Umur (17-35, tekan Enter untuk default 21): ").strip()
        if teks == "":
            return 21
        if teks.isdigit():
            umur = int(teks)
            if 17 <= umur <= 35:
                return umur
        print("Masukkan angka umur antara 17 sampai 35.")


def minta_skor(pertanyaan, pilihan):
    """Menampilkan satu pertanyaan beserta pilihan 0-3 dan mengembalikan skor int."""
    print(f"\n{pertanyaan}")
    for opsi in pilihan:
        print(f"  {opsi}")
    while True:
        jawab = input("Jawaban (0/1/2/3): ").strip()
        if jawab in ["0", "1", "2", "3"]:
            return int(jawab)
        print("Input tidak valid. Masukkan angka 0, 1, 2, atau 3.")


def tanya_bagian(daftar_soal, judul, pilihan=None):
    """Menjalankan serangkaian pertanyaan dan mengembalikan total skornya."""
    print(f"\n--- {judul} ---")
    total = 0
    if pilihan is not None:
        for teks in daftar_soal:
            total += minta_skor(teks, pilihan)
    else:
        for teks, opsi in daftar_soal:
            total += minta_skor(teks, opsi)
    return total


def jalankan_kuesioner():
    """Mengumpulkan biodata, menjalankan kuesioner DASS-42 & PSQI, lalu menampilkan hasil."""
    garis()
    print("ISI KUESIONER (Kondisi selama 1 minggu terakhir)")
    garis()

    nama_bersih = minta_nama()
    gender = minta_gender()
    umur = minta_umur()

    s_stres = tanya_bagian(SOAL_STRES, "Bagian A: Tingkat Stres (DASS-42)", PILIHAN_DASS)
    s_cemas = tanya_bagian(SOAL_CEMAS, "Bagian B: Tingkat Kecemasan (DASS-42)", PILIHAN_DASS)
    s_depresi = tanya_bagian(SOAL_DEPRESI, "Bagian C: Tingkat Depresi (DASS-42)", PILIHAN_DASS)
    s_tidur = tanya_bagian(SOAL_TIDUR, "Bagian D: Kualitas Tidur (PSQI)")

    k_stres, k_cemas = cek_stres(s_stres), cek_cemas(s_cemas)
    k_depresi, k_tidur = cek_depresi(s_depresi), cek_tidur(s_tidur)

    simpan_riwayat(
        nama_bersih, gender, umur,
        s_stres, k_stres, s_cemas, k_cemas,
        s_depresi, k_depresi, s_tidur, k_tidur,
    )
    mirip_stres, mirip_tidur = cek_kemiripan_jurnal(k_stres, k_tidur)

    print()
    garis()
    print(f"HASIL TES UNTUK {nama_bersih} (Tersimpan ke riwayat_tes.csv)")
    garis()
    print(f"  Stres          : {s_stres}/{len(SOAL_STRES) * 3} ({k_stres})")
    print(f"  Kecemasan      : {s_cemas}/{len(SOAL_CEMAS) * 3} ({k_cemas})")
    print(f"  Depresi        : {s_depresi}/{len(SOAL_DEPRESI) * 3} ({k_depresi})")
    print(f"  Kualitas Tidur : {s_tidur}/{len(SOAL_TIDUR) * 3} ({k_tidur})")

    print("\n[Kemiripan dengan 245 Responden (3 Jurnal)]")
    print(f"  - Stres : {mirip_stres.replace('**', '')}")
    print(f"  - Tidur : {mirip_tidur.replace('**', '')}")

    print(f"\n[Saran Stres ({k_stres})]")
    for poin in ambil_saran_stres(k_stres):
        print(f"  - {poin}")

    print(f"\n[Saran Tidur ({k_tidur})]")
    for poin in ambil_saran_tidur(k_tidur):
        print(f"  - {poin}")
    print()


def tampilkan_riwayat():
    """Menampilkan hasil tes terbaru dan seluruh riwayat dari riwayat_tes.csv."""
    garis()
    print("HASIL & RIWAYAT TES")
    garis()
    if os.path.exists("riwayat_tes.csv"):
        df_riwayat = pd.read_csv("riwayat_tes.csv")
        print("\n[Hasil Tes Paling Baru]")
        print(df_riwayat.tail(1).to_string(index=False))
        print("\n[Semua Riwayat Pengguna]")
        print(df_riwayat.to_string(index=False))
    else:
        print("\nBelum ada data tes. Silakan isi kuesioner di menu 2 dulu.")
    print()


def main():
    garis()
    print("Aplikasi Deteksi Dini Stres & Kualitas Tidur Mahasiswa")
    print("Instrumen baku DASS-42 & PSQI berdasarkan rujukan 3 Jurnal Ilmiah.")
    garis()

    while True:
        print("Menu Utama:")
        print("  1. Pengenalan & 3 Jurnal")
        print("  2. Isi Kuesioner")
        print("  3. Hasil & Riwayat")
        print("  0. Keluar")

        pilihan = input("Pilih menu (0-3): ").strip()
        print()

        if pilihan == "1":
            tampilkan_pengenalan()
        elif pilihan == "2":
            jalankan_kuesioner()
        elif pilihan == "3":
            tampilkan_riwayat()
        elif pilihan == "0":
            print("Terima kasih, jaga kesehatan dan pola tidurmu!")
            break
        else:
            print("Pilihan tidak dikenali. Silakan pilih 0, 1, 2, atau 3.\n")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
