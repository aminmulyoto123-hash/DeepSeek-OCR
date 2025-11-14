# Quick Start Guide

Panduan cepat untuk menjalankan aplikasi DeepSeek OCR Clone.

## Pilihan 1: Jalankan dengan Script (Termudah)

### Linux/Mac:
```bash
cd clone-app
./run.sh
```

### Windows:
```cmd
cd clone-app
run.bat
```

Script akan otomatis:
- Membuat virtual environment
- Install dependencies
- Membuat folder yang diperlukan
- Menjalankan aplikasi

## Pilihan 2: Manual Setup

### 1. Masuk ke folder
```bash
cd clone-app
```

### 2. (Opsional) Buat virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate     # Windows
```

### 3. Install dependencies minimal
```bash
pip install Flask Werkzeug Pillow
```

### 4. Jalankan aplikasi
```bash
python app.py
```

## Akses Aplikasi

Buka browser dan akses:
```
http://localhost:5000
```

## Mode Demo vs Full OCR

### Mode Demo (Default)
- Tidak perlu GPU
- Tidak perlu download model
- Hanya untuk testing UI
- Akan menampilkan text placeholder

### Mode Full OCR
Untuk menggunakan OCR sebenarnya:

1. Install dependencies lengkap:
```bash
pip install torch torchvision transformers
```

2. Edit `app.py`, uncomment baris:
```python
load_model()
```

3. Jalankan aplikasi (model akan didownload otomatis)

**Catatan:** Memerlukan:
- GPU dengan CUDA
- 8GB+ VRAM
- Koneksi internet untuk download model

## Tips Penggunaan

1. **Upload Gambar**: Klik atau drag-drop file
2. **Pilih Mode**: Pilih mode OCR sesuai kebutuhan
3. **Proses**: Klik tombol "Proses OCR"
4. **Copy**: Gunakan tombol "Salin Text" untuk copy hasil

## Troubleshooting

### Port 5000 sudah digunakan?
Edit `app.py`, ganti port:
```python
app.run(debug=True, host='0.0.0.0', port=8080)
```

### Dependencies error?
Coba install satu per satu:
```bash
pip install Flask
pip install Werkzeug
pip install Pillow
```

### Permission denied di Linux?
```bash
chmod +x run.sh
```

## Next Steps

- Baca `README.md` untuk dokumentasi lengkap
- Coba berbagai mode OCR
- Customize UI di `static/css/style.css`
- Tambah fitur di `app.py`

---

Selamat mencoba! 🚀
