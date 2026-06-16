<div align="center">

# 📸 FrameVault
### Web-Based Photography Gallery & REST API

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-5.x-green?style=flat-square&logo=django)
![DRF](https://img.shields.io/badge/Django_REST_Framework-red?style=flat-square)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightblue?style=flat-square&logo=sqlite)

FrameVault adalah aplikasi galeri fotografi berbasis web yang memungkinkan pengguna menjelajahi koleksi foto secara visual dan terorganisir. Selain menyediakan halaman publik dan dashboard admin, aplikasi ini juga menyediakan REST API untuk pengelolaan data kategori, koleksi, dan foto.

</div>

---

# ✨ Fitur Utama

## 🌐 Halaman Publik

- Landing Page modern
- Gallery Photo
- Detail Photo
- Featured Photos
- Filter berdasarkan kategori
- Showcase koleksi foto

## 🔐 Dashboard Admin

- Login & Logout Admin
- Dashboard Statistik
- CRUD Photo
- CRUD Category
- CRUD Collection
- Upload gambar
- Featured Photo Management

## 🔗 REST API

### Category API
- GET Category
- POST Category
- PUT Category
- DELETE Category

### Collection API
- GET Collection
- POST Collection
- PUT Collection
- DELETE Collection

### Photo API
- GET Photo
- POST Photo
- PUT Photo
- DELETE Photo

---

# 🛠️ Teknologi

| Layer | Teknologi |
|---------|---------|
| Backend | Django |
| API | Django REST Framework |
| Frontend | HTML + Tailwind CSS |
| Database | SQLite |
| Authentication | Django Authentication |
| Image Handling | Pillow |

---

# 📂 Struktur Project

```text
FrameVault/
│
├── manage.py
├── requirements.txt
├── README.md
│
├── framevault/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── gallery/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   ├── migrations/
│   └── templates/
│
├── media/
└── static/
```

---

# 🚀 Instalasi

## 1. Clone Repository

```bash
git clone https://github.com/nrulizzati/FrameVault.git
cd FrameVault
```

---

## 2. Buat Virtual Environment

```bash
python -m venv env
```

Aktifkan environment:

### Windows

```bash
env\Scripts\activate
```

### Linux / MacOS

```bash
source env/bin/activate
```

---

## 3. Install Dependency

```bash
pip install -r requirements.txt
```

---

## 4. Migrasi Database

```bash
python manage.py migrate
```

---

## 5. Buat Superuser

```bash
python manage.py createsuperuser
```

---

## 6. Jalankan Server

```bash
python manage.py runserver
```

Akses:

```text
http://127.0.0.1:8000
```

---

# 🌐 URL Utama

## Public

| URL | Deskripsi |
|------|------|
| / | Home |
| /gallery/ | Gallery |
| /photo/<id>/ | Detail Photo |

---

## Dashboard

| URL | Deskripsi |
|------|------|
| /login/ | Login Admin |
| /dashboard/ | Dashboard |
| /dashboard/photos/ | Manage Photos |
| /dashboard/categories/ | Manage Categories |
| /dashboard/collections/ | Manage Collections |

---

# 🔗 REST API Endpoint

## Category

| Method | Endpoint |
|---------|---------|
| GET | /api/categories/ |
| POST | /api/categories/ |
| PUT | /api/categories/{id}/ |
| DELETE | /api/categories/{id}/ |

---

## Collection

| Method | Endpoint |
|---------|---------|
| GET | /api/collections/ |
| POST | /api/collections/ |
| PUT | /api/collections/{id}/ |
| DELETE | /api/collections/{id}/ |

---

## Photo

| Method | Endpoint |
|---------|---------|
| GET | /api/photos/ |
| POST | /api/photos/ |
| PUT | /api/photos/{id}/ |
| DELETE | /api/photos/{id}/ |

---

# 🧪 Pengujian API

Seluruh endpoint REST API telah diuji menggunakan Postman dengan metode:

- GET
- POST
- PUT
- DELETE

Pengujian dilakukan untuk:

- Category API
- Collection API
- Photo API

Setiap endpoint berhasil mengembalikan response JSON sesuai operasi CRUD yang dilakukan.

---

# 📄 Repository

GitHub:

https://github.com/nrulizzati/FrameVault