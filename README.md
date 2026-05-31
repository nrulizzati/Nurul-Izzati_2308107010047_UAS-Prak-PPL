<div align="center">

# 📸 FrameVault
### Aplikasi Galeri Fotografi Berbasis Web

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-6.0-green?style=flat-square&logo=django)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightblue?style=flat-square&logo=sqlite)
![License](https://img.shields.io/badge/License-Academic-orange?style=flat-square)

**FrameVault** adalah aplikasi web galeri fotografi yang memungkinkan pengunjung umum menjelajahi koleksi foto secara estetik, sementara admin dapat mengelola seluruh konten melalui dashboard khusus yang dilindungi login.

</div>

## Fitur

### Halaman Publik (Tanpa Login)
| Fitur | Keterangan |
|---|---|
| 🏠 Landing Page | Hero section, foto featured, statistik, navigasi ke galeri & koleksi |
| 🖼️ Halaman Galeri | Grid semua foto yang dipublish |
| 🔍 Filter Kategori | Filter foto berdasarkan kategori (Landscape, Portrait, dll) |
| 🔎 Pencarian | Cari foto berdasarkan judul, deskripsi, atau lokasi |
| 📄 Detail Foto | Judul, deskripsi, fotografer, lokasi, tanggal, & foto terkait |
| 📁 Halaman Koleksi | Jelajahi foto berdasarkan album/koleksi |

### Dashboard Admin (Wajib Login)
| Fitur | Keterangan |
|---|---|
| 🔑 Login Admin | Halaman login khusus dengan validasi `is_staff` |
| 📊 Dashboard Overview | Statistik total foto, kategori, koleksi |
| 📷 CRUD Foto | Tambah, lihat, edit, hapus foto + toggle featured/published |
| 🏷️ CRUD Kategori | Kelola kategori foto beserta icon & deskripsi |
| 📂 CRUD Koleksi | Kelola album/koleksi foto dengan cover image |
| 🚪 Logout | Keluar dari sesi admin |

---

## Teknologi

| Layer | Teknologi | Keterangan |
|---|---|---|
| **Backend** | Django 6.x (Python) | Framework web utama, pola MVT |
| **Database** | SQLite | Database bawaan Django untuk development |
| **Frontend** | HTML + Tailwind CSS | Tampilan responsif dan modern |
| **Auth** | Django Built-in Auth | Sistem autentikasi bawaan Django |
| **Image** | Pillow | Library pemrosesan gambar untuk upload foto |

---

## Struktur Folder

```
framevault/                     ← Root project
├── manage.py                   ← Entry point Django
├── requirements.txt            ← Daftar dependensi
├── README.md                   ← Dokumentasi project
├── .gitignore                  ← File yang diabaikan Git
│
├── framevault/                 ← Konfigurasi project Django
│   ├── __init__.py
│   ├── settings.py             ← Pengaturan project (DB, static, media, dll)
│   ├── urls.py                 ← URL routing utama
│   ├── asgi.py
│   └── wsgi.py
│
├── gallery/                    ← App utama
│   ├── models.py               ← Model: Photo, Category, Collection
│   ├── views.py                ← Logic view publik & dashboard admin
│   ├── forms.py                ← Form untuk CRUD
│   ├── urls.py                 ← URL routing gallery
│   ├── admin.py                ← Konfigurasi Django Admin
│   ├── apps.py
│   ├── migrations/             ← File migrasi database
│   └── templates/
│       ├── base.html           ← Base template publik
│       ├── public/             ← Template halaman publik
│       │   ├── home.html       ← Landing page
│       │   ├── gallery.html    ← Halaman galeri & filter
│       │   └── detail.html     ← Detail foto
│       └── dashboard/          ← Template halaman admin
│           ├── dashboard_base.html   ← Base layout dashboard
│           ├── login.html            ← Halaman login admin
│           ├── dashboard.html        ← Halaman utama dashboard
│           ├── photo_list.html       ← Daftar foto
│           ├── photo_form.html       ← Form tambah/edit foto
│           ├── category_list.html    ← Daftar kategori
│           ├── category_form.html    ← Form tambah/edit kategori
│           ├── collection_list.html  ← Daftar koleksi
│           └── collection_form.html  ← Form tambah/edit koleksi
│
├── media/                      ← Foto yang diupload (otomatis terbuat)
└── static/                     ← File CSS & JS statis
```

---

## ⚙️ Instalasi

### Prasyarat
Pastikan sudah terinstall:
- **Python 3.10+** → [Download](https://www.python.org/downloads/)
- **pip** (biasanya sudah terinstall bersama Python)
- **Git** → [Download](https://git-scm.com/)

---

### 1. Clone Repository

```bash
git clone https://github.com/nrulizzati/Nurul-Izzati_2308107010047_UAS-Prak-PPL.git
cd Nurul-Izzati_2308107010047_UAS-Prak-PPL
```

---

### 2. Buat & Aktifkan Virtual Environment

```bash
# Buat virtual environment
python -m venv venv
```

**Aktifkan virtual environment:**

- Windows (Command Prompt):
  ```bash
  venv\Scripts\activate
  ```
- Windows (PowerShell):
  ```bash
  venv\Scripts\Activate.ps1
  ```
- Mac / Linux:
  ```bash
  source venv/bin/activate
  ```

> Jika berhasil, terminal akan menampilkan `(venv)` di depan prompt.

---

### 3. Install Dependensi

```bash
pip install -r requirements.txt
```

---

### 4. Jalankan Migrasi Database

```bash
python manage.py migrate
```

---

### 5. Buat Akun Admin

```bash
python manage.py createsuperuser
```

Isi data yang diminta:
```
Username: admin
Email: admin@gmail.com
Password: framevaultadmin
Password (again): framevaultadmin
```

> ✅ Akun yang dibuat via `createsuperuser` otomatis memiliki akses penuh ke dashboard admin.

---

### 6. Jalankan Server

```bash
python manage.py runserver
```

Buka browser dan akses → **http://127.0.0.1:8000**

---

## 📖 Penggunaan

### Sebagai Pengunjung (Publik)
1. Buka **http://127.0.0.1:8000** untuk melihat landing page
2. Klik **"Lihat Galeri"** untuk menjelajahi semua foto
3. Gunakan filter kategori atau kolom pencarian untuk menemukan foto
4. Klik foto untuk melihat detail lengkap
5. Buka menu **"Koleksi"** untuk menjelajahi album foto

### Sebagai Admin
1. Buka **http://127.0.0.1:8000/admin-panel/login/**
2. Login dengan akun yang dibuat via `createsuperuser`
3. Kelola konten melalui menu di sidebar:
   - **Foto** → Upload dan kelola foto
   - **Kategori** → Tambah/edit kategori foto
   - **Koleksi** → Buat dan kelola album foto
4. Klik **"Logout"** saat selesai

---

## 🌐 Daftar URL

### Halaman Publik
| URL | Halaman |
|---|---|
| `/` | Landing page |
| `/gallery/` | Galeri semua foto |
| `/gallery/?category=<slug>` | Filter foto per kategori |
| `/gallery/?q=<keyword>` | Pencarian foto |
| `/gallery/<id>/` | Detail foto |
| `/collections/` | Daftar koleksi |
| `/collections/<id>/` | Detail koleksi |

### Dashboard Admin
| URL | Halaman |
|---|---|
| `/admin-panel/login/` | Login admin |
| `/admin-panel/` | Dashboard overview |
| `/admin-panel/photos/` | Daftar foto |
| `/admin-panel/photos/create/` | Tambah foto |
| `/admin-panel/photos/<id>/edit/` | Edit foto |
| `/admin-panel/photos/<id>/delete/` | Hapus foto |
| `/admin-panel/categories/` | Daftar kategori |
| `/admin-panel/categories/create/` | Tambah kategori |
| `/admin-panel/categories/<id>/edit/` | Edit kategori |
| `/admin-panel/categories/<id>/delete/` | Hapus kategori |
| `/admin-panel/collections/` | Daftar koleksi |
| `/admin-panel/collections/create/` | Tambah koleksi |
| `/admin-panel/collections/<id>/edit/` | Edit koleksi |
| `/admin-panel/collections/<id>/delete/` | Hapus koleksi |
| `/admin-panel/logout/` | Logout admin |

---

