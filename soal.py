# ==============================================================================
# FILE: soal.py
# TUGAS: Menyimpan daftar soal (masing-masing 6 soal) & aturan kategori skor
# ==============================================================================

# Pilihan jawaban standar DASS (angka di depan otomatis jadi skor 0-3)
PILIHAN_DASS = [
    "0 = Tidak pernah",
    "1 = Kadang-kadang",
    "2 = Sering",
    "3 = Hampir selalu",
]

# 1. DAFTAR 6 PERTANYAAN STRES (Adaptasi DASS-42)
SOAL_STRES = [
    "1. Saya merasa mudah marah karena hal-hal kecil atau sepele.",
    "2. Saya cenderung bereaksi berlebihan terhadap suatu situasi.",
    "3. Saya merasa kesulitan untuk bersantai atau relaksasi.",
    "4. Saya merasa banyak menghabiskan energi karena rasa cemas.",
    "5. Saya merasa tidak sabaran ketika mengalami penundaan (misal menunggu atau macet).",
    "6. Saya kesulitan untuk kembali tenang setelah ada sesuatu yang mengganggu.",
]

# 2. DAFTAR 6 PERTANYAAN KECEMASAN (Adaptasi DASS-42)
SOAL_CEMAS = [
    "1. Saya merasa mulut saya terasa kering.",
    "2. Saya mengalami kesulitan bernapas (misalnya napas cepat atau sesak padahal tidak habis olahraga).",
    "3. Saya berkeringat secara berlebihan padahal cuaca tidak panas dan tidak habis olahraga.",
    "4. Saya merasa ketakutan tanpa alasan yang jelas.",
    "5. Saya merasakan jantung berdebar kencang padahal tidak sedang beraktivitas berat.",
    "6. Saya merasa mudah panik.",
]

# 3. DAFTAR 6 PERTANYAAN DEPRESI (Adaptasi DASS-42)
SOAL_DEPRESI = [
    "1. Saya tidak dapat merasakan hal yang positif sama sekali.",
    "2. Saya merasa pesimis dan tidak ada hal yang dapat diharapkan di masa depan.",
    "3. Saya merasa sedih dan tertekan.",
    "4. Saya merasa diri saya tidak layak atau tidak berharga.",
    "5. Saya tidak dapat menikmati hal-hal yang saya lakukan.",
    "6. Saya sulit menumbuhkan inisiatif untuk memulai suatu pekerjaan.",
]

# 4. DAFTAR 6 KOMPONEN KUALITAS TIDUR (Adaptasi PSQI) + KETERANGAN JAWABAN
SOAL_TIDUR = [
    ("1. Kualitas tidur keseluruhan sebulan terakhir?", ["0 = Sangat baik", "1 = Cukup baik", "2 = Kurang baik", "3 = Sangat buruk"]),
    ("2. Lama waktu yang dibutuhkan sampai tertidur?", ["0 = < 15 menit", "1 = 16 - 30 menit", "2 = 31 - 60 menit", "3 = > 60 menit"]),
    ("3. Rata-rata durasi tidur efektif per malam?", ["0 = > 7 jam", "1 = 6 - 7 jam", "2 = 5 - 6 jam", "3 = < 5 jam"]),
    ("4. Efisiensi tidur (lama tidur dibanding waktu di kasur)?", ["0 = > 85% (nyenyak)", "1 = 75 - 84%", "2 = 65 - 74%", "3 = < 65% (sering terjaga)"]),
    ("5. Seberapa sering terbangun tengah malam / mimpi buruk / gerah?", ["0 = Tidak pernah", "1 = < 1x seminggu", "2 = 1 - 2x seminggu", "3 = 3x atau lebih/minggu"]),
    ("6. Seberapa sering mengantuk atau sulit fokus di siang hari?", ["0 = Tidak ada masalah", "1 = Sedikit masalah", "2 = Ada masalah", "3 = Masalah besar"]),
]


# 5. ATURAN PENENTU KATEGORI SKOR (Proporsional untuk 6 soal, skor maks 18)
def cek_stres(skor):
    # Batas skor disesuaikan dari 14 soal -> 6 soal (maksimal skor 18)
    if skor <= 6:
        return "Normal"
    elif skor <= 8:
        return "Stres Ringan"
    elif skor <= 11:
        return "Stres Sedang"
    elif skor <= 14:
        return "Stres Berat"
    else:
        return "Stres Sangat Berat"


def cek_cemas(skor):
    # Batas skor disesuaikan dari 14 soal -> 6 soal (maksimal skor 18)
    if skor <= 3:
        return "Normal"
    elif skor <= 4:
        return "Kecemasan Ringan"
    elif skor <= 6:
        return "Kecemasan Sedang"
    elif skor <= 8:
        return "Kecemasan Berat"
    else:
        return "Kecemasan Sangat Berat"


def cek_depresi(skor):
    # Batas skor disesuaikan dari 14 soal -> 6 soal (maksimal skor 18)
    if skor <= 4:
        return "Normal"
    elif skor <= 6:
        return "Depresi Ringan"
    elif skor <= 9:
        return "Depresi Sedang"
    elif skor <= 12:
        return "Depresi Berat"
    else:
        return "Depresi Sangat Berat"


def cek_tidur(skor):
    # Batas skor disesuaikan dari 7 soal -> 6 soal (maksimal skor 18, > 4 tidur buruk)
    if skor <= 4:
        return "Kualitas Tidur Baik"
    else:
        return "Kualitas Tidur Buruk"