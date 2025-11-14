# 🚀 Demo Guide - Aplikasi Clone OCR

Panduan lengkap untuk menjalankan aplikasi DeepSeek OCR Clone yang baru saja dibuat.

## 📁 Struktur Proyek Yang Telah Dibuat

```
clone-app/ (sekarang berada di /vercel/sandbox/)
├── app.py                    # Flask backend
├── config.py                 # Konfigurasi aplikasi
├── requirements.txt          # Dependencies Python
├── .env.example             # Template environment variables
├── .gitignore               # Git ignore rules
│
├── run.sh                   # Startup script (Linux/Mac)
├── run.bat                  # Startup script (Windows)
│
├── README.md                # Dokumentasi lengkap
├── QUICKSTART.md            # Panduan cepat
├── example_api_usage.py     # Contoh penggunaan API
│
├── static/
│   ├── css/
│   │   └── style.css       # Styling aplikasi
│   ├── js/
│   │   └── main.js         # JavaScript logic
│   └── uploads/            # Folder upload files
│
├── templates/
│   └── index.html          # HTML template utama
│
└── models/                  # Model cache directory
```

## 🎯 Cara Menjalankan

### Opsi 1: Quick Start (Termudah)

```bash
# Linux/Mac
./run.sh

# Windows
run.bat
```

### Opsi 2: Manual

```bash
# 1. Install dependencies minimal (untuk demo)
pip install Flask Werkzeug Pillow

# 2. Jalankan aplikasi
python app.py

# 3. Buka browser
# http://localhost:5000
```

## 🔧 Mode Aplikasi

### Mode Demo (Default - Tidak Perlu GPU)
- Cocok untuk testing UI/UX
- Tidak perlu download model
- Hasil OCR adalah placeholder text
- Berfungsi di laptop/PC biasa

### Mode Full OCR (Memerlukan GPU)
```bash
# Install dependencies lengkap
pip install torch torchvision transformers

# Edit app.py, uncomment:
# load_model()

# Jalankan
python app.py
```

## 📋 Fitur Aplikasi

1. **Upload File**
   - Drag & drop atau klik untuk upload
   - Support: JPG, PNG, GIF, BMP, PDF
   - Max size: 16MB

2. **4 Mode OCR**
   - Free OCR: Ekstraksi teks cepat
   - Markdown: Konversi dokumen ke markdown
   - Detailed: Deskripsi gambar lengkap
   - Figure: Parse chart/grafik

3. **UI Modern**
   - Responsive design
   - Preview gambar
   - Copy hasil ke clipboard
   - Status indicator

## 🧪 Testing

### Test 1: Cek Status API
```bash
curl http://localhost:5000/api/status
```

### Test 2: Upload via API
```python
# Gunakan example_api_usage.py
python example_api_usage.py
```

### Test 3: Manual Testing
1. Buka http://localhost:5000
2. Upload gambar sample
3. Pilih mode OCR
4. Klik "Proses OCR"

## 📝 Customization

### Ubah Port
Edit `app.py` di bagian bawah:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Ganti 5000 ke 8080
```

### Ubah Styling
Edit `static/css/style.css`:
```css
:root {
    --primary-color: #your-color;
}
```

### Tambah Mode OCR Baru
Edit `app.py` di fungsi `perform_ocr()`:
```python
prompts = {
    'custom': "<image>\nYour custom prompt here"
}
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Linux/Mac
lsof -ti:5000 | xargs kill -9

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Dependencies Error
```bash
# Install satu per satu
pip install --upgrade pip
pip install Flask==3.0.0
pip install Werkzeug==3.0.1
pip install Pillow==10.1.0
```

### Permission Denied (Linux)
```bash
chmod +x run.sh
chmod 755 static/uploads
```

## 📚 File Penting

| File | Deskripsi |
|------|-----------|
| `app.py` | Main Flask application - backend logic |
| `templates/index.html` | Frontend HTML |
| `static/css/style.css` | Styling dan design |
| `static/js/main.js` | JavaScript interactivity |
| `config.py` | Configuration settings |
| `README.md` | Full documentation |
| `QUICKSTART.md` | Quick start guide |

## 🎨 Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **ML Model**: DeepSeek-OCR
- **ML Framework**: PyTorch, Transformers

## 📦 Dependencies

### Minimal (Demo Mode)
- Flask 3.0.0
- Werkzeug 3.0.1
- Pillow 10.1.0

### Full (OCR Mode)
- torch 2.1.0
- transformers 4.35.0
- flash-attn 2.5.0 (opsional, untuk performa)

## 🚀 Next Steps

1. **Jalankan Demo Mode** untuk test UI
2. **Baca README.md** untuk dokumentasi lengkap
3. **Customize** sesuai kebutuhan Anda
4. **Deploy** (gunakan Docker atau cloud platform)

## 💡 Tips

- Mulai dengan demo mode dulu
- Test dengan berbagai jenis gambar
- Coba semua mode OCR
- Customize UI sesuai brand Anda
- Tambah fitur sesuai kebutuhan

## 🔗 Resources

- [DeepSeek-OCR GitHub](https://github.com/deepseek-ai/DeepSeek-OCR)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PyTorch Documentation](https://pytorch.org/docs/)

## ✅ Checklist Setup

- [ ] File sudah dibuat semua
- [ ] Dependencies terinstall
- [ ] Aplikasi bisa dijalankan
- [ ] UI bisa diakses di browser
- [ ] Upload file berfungsi
- [ ] OCR mode bisa dipilih
- [ ] Hasil bisa ditampilkan

---

**Selamat! Aplikasi clone OCR Anda siap digunakan!** 🎉

Untuk pertanyaan lebih lanjut, cek:
- README.md untuk dokumentasi lengkap
- QUICKSTART.md untuk panduan cepat
- example_api_usage.py untuk contoh API

**Happy Coding!** 💻
