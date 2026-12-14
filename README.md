# TOLONG UPI

![TOLONG UPI](https://img.shields.io/badge/TOLONG-UPI-56BEB8?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Rich](https://img.shields.io/badge/Rich-Terminal_UI-7C3AED?style=for-the-badge)

Aplikasi terminal berbasis Python yang menghubungkan mahasiswa yang membutuhkan
bantuan dengan mahasiswa lain yang bersedia menyelesaikannya. Semua data disimpan
secara lokal menggunakan JSON, sehingga aplikasi dapat dijalankan tanpa server
atau database eksternal.

## Daftar Isi

- [Fitur](#fitur)
- [Prasyarat](#prasyarat)
- [Instalasi](#instalasi)
- [Menjalankan Aplikasi](#menjalankan-aplikasi)
- [Penggunaan](#penggunaan)
- [Struktur Proyek](#struktur-proyek)
- [Format Data](#format-data)
- [Kontribusi](#kontribusi)
- [Lisensi](#lisensi)

## Fitur

- Registrasi dan login pengguna
- Validasi username dan kata sandi
- Penyimpanan kata sandi menggunakan hash SHA-256
- Pembuatan permintaan bantuan berdasarkan kategori
- Penentuan deskripsi dan imbalan dalam rupiah
- Penampilan permintaan terbuka dari pengguna lain
- Pengambilan permintaan beserta pembaruan status
- Riwayat permintaan yang dibuat dan diterima
- Tampilan terminal interaktif menggunakan Rich
- Penyimpanan data lokal dalam file JSON

## Prasyarat

Pastikan perangkat memiliki:

- Python 3
- Git
- Library `rich`

## Instalasi

Clone repository:

```bash
git clone https://github.com/ahmdbg/tolongUPI.git
cd tolongUPI
```

Pasang dependency:

```bash
python -m pip install rich
```

## Menjalankan Aplikasi

### Linux atau macOS

```bash
python main.py
```

### Windows

Melalui Command Prompt atau PowerShell:

```powershell
python main.py
```

Atau jalankan skrip batch:

```bat
run.bat
```

## Penggunaan

1. Pilih **Register** untuk membuat akun.
2. Masukkan username yang belum terdaftar.
3. Masukkan kata sandi minimal 6 karakter dan konfirmasi kata sandi.
4. Pilih **Login**, lalu masukkan username dan kata sandi.
5. Pada dashboard, pilih salah satu menu:
   - **Create Request** untuk membuat permintaan bantuan
   - **View Requests** untuk melihat permintaan yang dibuat atau diterima
   - **Get Request** untuk mengambil permintaan terbuka milik pengguna lain
   - **Submit Result** untuk mengirim hasil permintaan yang telah diterima
   - **Logout** untuk keluar dari akun

### Kategori Permintaan

- Desain
- Akademik
- Programming
- Editing

### Status Permintaan

| Status | Keterangan |
| --- | --- |
| `open` | Permintaan belum diambil |
| `taken` | Permintaan sudah diambil pengguna lain |
| `submitted` | Hasil permintaan sudah dikirim untuk konfirmasi |

### Alur Singkat

```text
Main Menu
  |
  +-- Register --> Validasi akun --> Hash kata sandi --> users.json
  |
  +-- Login --> Cocokkan kredensial --> Dashboard pengguna
                                         |
                                         +-- Create Request --> requests.json
                                         +-- View Requests --> Tampilkan data pengguna
                                         +-- Get Request --> Status "taken" + penerima
                                         +-- Logout
  |
  +-- Exit
```

## Struktur Proyek

| File | Keterangan |
| --- | --- |
| `main.py` | Menu utama, dashboard, dan alur aplikasi |
| `login.py` | Registrasi, autentikasi, dan hash kata sandi |
| `post_request.py` | Validasi dan pembuatan permintaan |
| `get_request.py` | Menampilkan serta mengambil permintaan terbuka |
| `view_request.py` | Menampilkan permintaan yang dibuat dan diterima |
| `users.json` | Penyimpanan akun pengguna |
| `requests.json` | Penyimpanan permintaan bantuan |
| `run.bat` | Menjalankan aplikasi pada Windows |

## Format Data

### `users.json`

File ini menyimpan pasangan username dan hash kata sandi SHA-256.

```json
{
  "username": "306098fa01257f8e4809cbdfca258d8c22c7fb12937cc2616ef06aa20fd8008e"
}
```

### `requests.json`

File ini menyimpan daftar permintaan dalam format JSON.

```json
[
  {
    "id": 1,
    "pemberi": "username",
    "jenis": "Programming",
    "deskripsi": "Memperbaiki error program Python",
    "imbalan": 30000,
    "status": "open",
    "penerima": null
  }
]
```

## Kontribusi

Kontribusi terbuka untuk pengembangan aplikasi.

1. Fork repository.
2. Buat branch baru untuk perubahan.
3. Jalankan dan uji aplikasi.
4. Commit perubahan.
5. Push branch ke fork.
6. Buat Pull Request.

## Lisensi

Repository saat ini belum menyertakan file lisensi. Tambahkan lisensi sebelum
proyek didistribusikan secara terbuka agar ketentuan penggunaan dan kontribusi
menjadi jelas.

---

Made with care by [ahmdbg](https://github.com/ahmdbg)
