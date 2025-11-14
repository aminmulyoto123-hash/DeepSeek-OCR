"""
Example: Cara menggunakan API aplikasi OCR secara programmatic
"""

import requests
import json

# Base URL aplikasi
BASE_URL = "http://localhost:5000"

def check_status():
    """Cek status aplikasi dan model"""
    response = requests.get(f"{BASE_URL}/api/status")
    data = response.json()

    print("Status Aplikasi:")
    print(f"  Model Loaded: {data['model_loaded']}")
    print(f"  CUDA Available: {data['cuda_available']}")
    print()

    return data

def upload_and_process_image(image_path, mode='free'):
    """
    Upload dan proses gambar untuk OCR

    Args:
        image_path: Path ke file gambar
        mode: Mode OCR ('free', 'markdown', 'detailed', 'figure')

    Returns:
        dict: Hasil OCR
    """
    # Buka file
    with open(image_path, 'rb') as f:
        files = {'file': f}
        data = {'mode': mode}

        # Upload dan proses
        response = requests.post(f"{BASE_URL}/upload", files=files, data=data)

    # Parse response
    result = response.json()

    if result.get('success'):
        print(f"Upload berhasil: {result['filename']}")
        print(f"File URL: {BASE_URL}{result['file_url']}")
        print()

        if result['result'].get('error'):
            print(f"Error OCR: {result['result']['error']}")
        else:
            print("Hasil OCR:")
            print("-" * 50)
            print(result['result']['text'])
            print("-" * 50)

        return result
    else:
        print(f"Error: {result.get('error')}")
        return None

def main():
    """Main function untuk contoh penggunaan"""
    print("=" * 60)
    print("Contoh Penggunaan API DeepSeek OCR Clone")
    print("=" * 60)
    print()

    # 1. Cek status
    print("1. Mengecek status aplikasi...")
    status = check_status()

    # 2. Upload dan proses gambar
    print("2. Upload dan proses gambar...")
    print()

    # Contoh file - ganti dengan path gambar Anda
    image_path = "path/to/your/image.jpg"

    # Gunakan berbagai mode
    modes = {
        'free': 'Free OCR (cepat)',
        'markdown': 'Convert to Markdown',
        'detailed': 'Deskripsi Detail',
        'figure': 'Parse Figure/Chart'
    }

    print(f"DEMO: Untuk menggunakan, ganti 'image_path' dengan path gambar Anda")
    print()
    print("Contoh mode yang tersedia:")
    for mode, description in modes.items():
        print(f"  - {mode}: {description}")
    print()

    # Uncomment baris di bawah untuk menggunakan
    # result = upload_and_process_image(image_path, mode='free')

if __name__ == "__main__":
    # Install requests jika belum ada
    # pip install requests

    main()
