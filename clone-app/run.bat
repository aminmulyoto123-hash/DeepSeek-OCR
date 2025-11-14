@echo off
REM DeepSeek OCR Clone App - Startup Script for Windows

echo ==================================
echo DeepSeek OCR Clone App
echo ==================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment tidak ditemukan.
    echo Membuat virtual environment...
    python -m venv venv
    echo Virtual environment berhasil dibuat!
    echo.
)

REM Activate virtual environment
echo Mengaktifkan virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo Dependencies belum terinstall.
    echo Installing dependencies...
    pip install Flask Werkzeug Pillow
    echo.
)

REM Create necessary directories
echo Memeriksa direktori...
if not exist "static\uploads\" mkdir static\uploads
if not exist "models\" mkdir models

REM Run the application
echo.
echo ==================================
echo Menjalankan aplikasi...
echo Aplikasi akan berjalan di: http://localhost:5000
echo Tekan Ctrl+C untuk menghentikan
echo ==================================
echo.

python app.py

pause
