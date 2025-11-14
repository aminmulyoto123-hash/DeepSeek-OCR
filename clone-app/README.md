# DeepSeek OCR - Clone App

Aplikasi web clone untuk OCR (Optical Character Recognition) menggunakan model DeepSeek-OCR. Aplikasi ini memungkinkan Anda untuk mengekstrak teks dari gambar dan dokumen PDF dengan mudah.

## Fitur

- 📤 Upload gambar (JPG, PNG, GIF, BMP) atau PDF
- 🔍 Multiple OCR modes:
  - Free OCR (ekstraksi teks cepat)
  - Convert to Markdown (dokumen ke markdown)
  - Deskripsi detail gambar
  - Parse figure/chart
- 🖼️ Preview gambar sebelum diproses
- 📋 Copy hasil OCR ke clipboard
- 🎨 UI modern dan responsive
- ⚡ Demo mode tanpa perlu install model

## Struktur Proyek

```
clone-app/
├── app.py                 # Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css    # Styling
│   ├── js/
│   │   └── main.js      # JavaScript logic
│   └── uploads/         # Uploaded files directory
├── templates/
│   └── index.html       # Main HTML template
└── models/              # Model cache directory
```

## Instalasi

### 1. Clone Repository

```bash
cd clone-app
```

### 2. Buat Virtual Environment (Opsional tapi Direkomendasikan)

```bash
python -m venv venv
source venv/bin/activate  # Untuk Linux/Mac
# atau
venv\Scripts\activate     # Untuk Windows
```

### 3. Install Dependencies

**Mode Demo (Tanpa Model OCR):**
```bash
pip install Flask Werkzeug Pillow
```

**Mode Lengkap (Dengan Model OCR):**
```bash
pip install -r requirements.txt
```

**Untuk menggunakan model DeepSeek-OCR penuh, Anda memerlukan:**
- GPU dengan CUDA support
- PyTorch dengan CUDA
- Transformers library
- Flash Attention

```bash
pip install torch==2.1.0 torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install transformers==4.35.0
pip install flash-attn==2.5.0 --no-build-isolation
```

## Cara Menjalankan

### Mode Demo (Tanpa Model)

```bash
python app.py
```

Aplikasi akan berjalan di: `http://localhost:5000`

### Mode Lengkap (Dengan Model)

1. Edit file `app.py`, uncomment baris berikut di bagian `if __name__ == '__main__'`:

```python
load_model()
```

2. Atau edit `config.py` dan set:

```python
LOAD_MODEL_ON_STARTUP = True
```

3. Jalankan aplikasi:

```bash
python app.py
```

**Catatan:** Download model akan dilakukan otomatis pada run pertama dan memerlukan koneksi internet. Model berukuran beberapa GB.

## Penggunaan

1. **Buka aplikasi** di browser: `http://localhost:5000`

2. **Upload gambar atau PDF:**
   - Klik pada area upload atau
   - Drag & drop file ke area upload

3. **Pilih mode OCR:**
   - Free OCR: Ekstraksi teks standar
   - Convert to Markdown: Untuk dokumen
   - Deskripsi Detail: Deskripsi gambar lengkap
   - Parse Figure: Untuk grafik dan chart

4. **Klik "Proses OCR"** dan tunggu hasilnya

5. **Hasil OCR** akan ditampilkan di bawah

6. **Klik "Salin Text"** untuk copy hasil ke clipboard

## Mode OCR

### Free OCR
Ekstraksi teks cepat dari gambar. Cocok untuk:
- Screenshot
- Foto dokumen
- Teks sederhana

### Convert to Markdown
Mengkonversi dokumen ke format Markdown dengan mempertahankan struktur. Cocok untuk:
- Dokumen scan
- PDF
- Artikel

### Deskripsi Detail
Memberikan deskripsi lengkap tentang isi gambar. Cocok untuk:
- Gambar kompleks
- Foto dengan konteks
- Analisa visual

### Parse Figure
Menganalisa dan mengekstrak informasi dari grafik. Cocok untuk:
- Chart dan grafik
- Diagram
- Visualisasi data

## Konfigurasi

Edit `config.py` untuk mengubah pengaturan:

```python
# Upload settings
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # Max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'pdf'}

# Model settings
MODEL_NAME = 'deepseek-ai/DeepSeek-OCR'
LOAD_MODEL_ON_STARTUP = False
USE_GPU = True

# OCR settings
DEFAULT_BASE_SIZE = 1024
DEFAULT_IMAGE_SIZE = 640
```

## API Endpoints

### GET `/`
Halaman utama aplikasi

### POST `/upload`
Upload dan proses file OCR

**Parameters:**
- `file`: File gambar atau PDF
- `mode`: Mode OCR (free, markdown, detailed, figure)

**Response:**
```json
{
  "success": true,
  "filename": "image.jpg",
  "file_url": "/static/uploads/image.jpg",
  "result": {
    "success": true,
    "text": "Hasil OCR..."
  }
}
```

### GET `/api/status`
Cek status model

**Response:**
```json
{
  "model_loaded": true,
  "cuda_available": true
}
```

## Troubleshooting

### Model tidak bisa di-load
- Pastikan Anda memiliki GPU dengan CUDA support
- Pastikan PyTorch terinstall dengan benar
- Cek koneksi internet untuk download model

### Out of Memory Error
- Kurangi `DEFAULT_BASE_SIZE` di config.py
- Gunakan gambar dengan resolusi lebih kecil
- Pastikan GPU memiliki VRAM cukup (minimal 8GB)

### File upload gagal
- Pastikan ukuran file < 16MB
- Pastikan format file didukung
- Cek permission folder `static/uploads/`

## Requirements Sistem

**Minimum (Demo Mode):**
- Python 3.8+
- 2GB RAM
- No GPU required

**Recommended (Full OCR):**
- Python 3.8+
- CUDA-capable GPU (8GB+ VRAM)
- 16GB+ RAM
- 50GB+ storage (untuk model)

## Teknologi yang Digunakan

- **Backend:** Flask (Python web framework)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **ML Model:** DeepSeek-OCR
- **ML Framework:** PyTorch, Transformers

## Lisensi

Educational purpose only. Untuk penggunaan komersial, silakan cek lisensi DeepSeek-OCR.

## Credits

- [DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) - Model OCR
- [Flask](https://flask.palletsprojects.com/) - Web framework
- [PyTorch](https://pytorch.org/) - Deep learning framework

## Kontribusi

Aplikasi ini dibuat untuk tujuan pembelajaran. Feel free to modify and improve!

## Support

Jika ada pertanyaan atau issue:
1. Cek dokumentasi DeepSeek-OCR: https://github.com/deepseek-ai/DeepSeek-OCR
2. Baca troubleshooting guide di atas
3. Check Flask documentation: https://flask.palletsprojects.com/

---

**Dibuat dengan ❤️ untuk pembelajaran AI dan OCR**
