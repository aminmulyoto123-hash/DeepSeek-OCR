# Development Setup Guide

Panduan setup environment development untuk DeepSeek OCR Clone App.

## Prerequisites

- Python 3.8 atau lebih baru
- pip (Python package manager)
- Git (opsional, untuk version control)
- Virtual environment (recommended)

## Step-by-Step Setup

### 1. Setup Python Virtual Environment

#### Linux/Mac:
```bash
# Buat virtual environment
python3 -m venv venv

# Aktifkan virtual environment
source venv/bin/activate

# Verify
which python
```

#### Windows:
```cmd
# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
venv\Scripts\activate

# Verify
where python
```

### 2. Install Dependencies

#### Mode Demo (Minimal):
```bash
pip install --upgrade pip
pip install Flask==3.0.0
pip install Werkzeug==3.0.1
pip install Pillow==10.1.0
```

#### Mode Full (Dengan OCR):
```bash
# Install minimal dependencies terlebih dahulu
pip install Flask==3.0.0 Werkzeug==3.0.1 Pillow==10.1.0

# Install PyTorch (pilih sesuai sistem Anda)
# CPU only:
pip install torch torchvision torchaudio

# CUDA 11.8:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# CUDA 12.1:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Install transformers
pip install transformers==4.35.0

# Optional: Flash Attention (untuk performa lebih baik)
pip install flash-attn==2.5.0 --no-build-isolation
```

### 3. Setup Environment Variables

```bash
# Copy template
cp .env.example .env

# Edit .env sesuai kebutuhan
nano .env  # atau text editor favorit Anda
```

### 4. Create Necessary Directories

```bash
mkdir -p static/uploads
mkdir -p models
chmod 755 static/uploads
```

### 5. Verify Installation

```bash
# Test import
python -c "import flask; print('Flask:', flask.__version__)"
python -c "import PIL; print('Pillow:', PIL.__version__)"

# Optional: Test PyTorch
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import torch; print('CUDA Available:', torch.cuda.is_available())"
```

## Development Tools (Opsional)

### Install Development Dependencies

```bash
pip install pytest         # Testing
pip install black          # Code formatting
pip install flake8         # Linting
pip install pylint         # Code analysis
```

### Setup Pre-commit Hooks (Opsional)

```bash
pip install pre-commit
pre-commit install
```

Create `.pre-commit-config.yaml`:
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black
  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
```

## IDE Setup

### Visual Studio Code

Recommended extensions:
- Python (ms-python.python)
- Pylance (ms-python.vscode-pylance)
- Flask Snippets
- HTML CSS Support

Create `.vscode/settings.json`:
```json
{
  "python.defaultInterpreterPath": "./venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.formatting.provider": "black",
  "editor.formatOnSave": true
}
```

### PyCharm

1. Open project folder
2. Configure Python Interpreter:
   - File → Settings → Project → Python Interpreter
   - Add Interpreter → Existing environment
   - Select `venv/bin/python`

## Running the Application

### Development Mode

```bash
# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Run with debug mode
export FLASK_ENV=development  # Linux/Mac
set FLASK_ENV=development     # Windows

python app.py
```

### Production Mode

```bash
# Set production config
export FLASK_ENV=production

# Run with gunicorn (Linux/Mac)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Run with waitress (Windows)
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

## Testing

### Manual Testing

```bash
# Start application
python app.py

# In another terminal, test API
curl http://localhost:5000/api/status

# Test upload
curl -X POST -F "file=@test_image.jpg" -F "mode=free" http://localhost:5000/upload
```

### Automated Testing (Coming Soon)

```bash
# Run tests
pytest tests/

# With coverage
pytest --cov=. tests/
```

## Debugging

### Enable Debug Mode

Edit `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
```

### Debug with VS Code

Create `.vscode/launch.json`:
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: Flask",
      "type": "python",
      "request": "launch",
      "module": "flask",
      "env": {
        "FLASK_APP": "app.py",
        "FLASK_ENV": "development"
      },
      "args": ["run", "--no-debugger", "--no-reload"],
      "jinja": true
    }
  ]
}
```

## Common Issues

### Issue: Module not found

**Solution:**
```bash
# Verify virtual environment is activated
which python  # Should show venv path

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: Port already in use

**Solution:**
```bash
# Linux/Mac
lsof -ti:5000 | xargs kill -9

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Or change port in app.py
```

### Issue: Permission denied for uploads folder

**Solution:**
```bash
chmod 755 static/uploads
```

### Issue: CUDA out of memory

**Solution:**
- Reduce `DEFAULT_BASE_SIZE` in `config.py`
- Use smaller images
- Close other GPU applications

## Project Structure for Development

```
project/
├── venv/                    # Virtual environment (don't commit)
├── .vscode/                 # VS Code settings (optional)
├── static/
│   ├── css/
│   ├── js/
│   └── uploads/            # Upload directory (don't commit files)
├── templates/
├── tests/                   # Unit tests (create this)
├── app.py                   # Main application
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── .env                    # Environment variables (don't commit)
├── .env.example           # Template (commit this)
└── .gitignore             # Git ignore rules
```

## Git Workflow

```bash
# Initialize git (if not already)
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: DeepSeek OCR Clone"

# Create repository on GitHub and push
git remote add origin <your-repo-url>
git push -u origin main
```

## Next Steps

1. Read `README.md` for full documentation
2. Check `QUICKSTART.md` for quick start
3. Run the application in demo mode
4. Try customizing the UI
5. Add new features
6. Deploy to production

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)
- [PyTorch Installation](https://pytorch.org/get-started/locally/)
- [Transformers Documentation](https://huggingface.co/docs/transformers/)

---

Happy Development! 🚀
