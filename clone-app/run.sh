#!/bin/bash

# DeepSeek OCR Clone App - Startup Script

echo "=================================="
echo "DeepSeek OCR Clone App"
echo "=================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment tidak ditemukan."
    echo "Membuat virtual environment..."
    python3 -m venv venv
    echo "Virtual environment berhasil dibuat!"
    echo ""
fi

# Activate virtual environment
echo "Mengaktifkan virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import flask" 2>/dev/null; then
    echo "Dependencies belum terinstall."
    echo "Installing dependencies..."
    pip install Flask Werkzeug Pillow
    echo ""
fi

# Create necessary directories
echo "Memeriksa direktori..."
mkdir -p static/uploads
mkdir -p models

# Run the application
echo ""
echo "=================================="
echo "Menjalankan aplikasi..."
echo "Aplikasi akan berjalan di: http://localhost:5000"
echo "Tekan Ctrl+C untuk menghentikan"
echo "=================================="
echo ""

python app.py
