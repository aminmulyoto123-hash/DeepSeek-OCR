from flask import Flask, render_template, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import os
import sys
from PIL import Image
import torch
from pathlib import Path
import json

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'pdf'}

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Global variable to hold the model
model = None
tokenizer = None
model_loaded = False

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def load_model():
    """Load DeepSeek-OCR model"""
    global model, tokenizer, model_loaded

    if model_loaded:
        return True

    try:
        # Import transformers
        from transformers import AutoModel, AutoTokenizer

        print("Loading DeepSeek-OCR model...")
        model_name = 'deepseek-ai/DeepSeek-OCR'

        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        model = AutoModel.from_pretrained(
            model_name,
            _attn_implementation='flash_attention_2',
            trust_remote_code=True,
            use_safetensors=True
        )
        model = model.eval().cuda().to(torch.bfloat16)

        model_loaded = True
        print("Model loaded successfully!")
        return True

    except Exception as e:
        print(f"Error loading model: {str(e)}")
        print("Running in demo mode without actual OCR capability")
        model_loaded = False
        return False

def perform_ocr(image_path, mode='free'):
    """Perform OCR on the image"""
    global model, tokenizer, model_loaded

    if not model_loaded:
        return {"error": "Model not loaded. Please check the model installation."}

    try:
        # Define prompts based on mode
        prompts = {
            'free': "<image>\nFree OCR. ",
            'markdown': "<image>\n<|grounding|>Convert the document to markdown. ",
            'detailed': "<image>\nDescribe this image in detail.",
            'figure': "<image>\nParse the figure."
        }

        prompt = prompts.get(mode, prompts['free'])

        # Create output directory
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'results')
        os.makedirs(output_path, exist_ok=True)

        # Perform OCR
        result = model.infer(
            tokenizer,
            prompt=prompt,
            image_file=image_path,
            output_path=output_path,
            base_size=1024,
            image_size=640,
            crop_mode=True,
            save_results=True,
            test_compress=True
        )

        return {"success": True, "text": result}

    except Exception as e:
        return {"error": str(e)}

@app.route('/')
def index():
    """Render main page"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and OCR processing"""

    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'File type not allowed'}), 400

    try:
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Get OCR mode from request
        mode = request.form.get('mode', 'free')

        # Perform OCR
        if model_loaded:
            result = perform_ocr(filepath, mode)
        else:
            # Demo mode - return sample text
            result = {
                "success": True,
                "text": "Demo mode: Model not loaded. This is sample OCR text.\n\nTo use actual OCR, please install the DeepSeek-OCR model according to the instructions in README.md"
            }

        # Return result with file URL
        return jsonify({
            'success': True,
            'filename': filename,
            'file_url': f'/static/uploads/{filename}',
            'result': result
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/status')
def status():
    """Check model status"""
    return jsonify({
        'model_loaded': model_loaded,
        'cuda_available': torch.cuda.is_available() if 'torch' in sys.modules else False
    })

@app.route('/static/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    # Try to load model on startup
    print("Initializing application...")
    print(f"CUDA available: {torch.cuda.is_available()}")

    # Uncomment the line below to load model on startup
    # load_model()

    print("Starting Flask server...")
    print("Note: Model loading is disabled by default. Enable it in app.py if you have the model installed.")

    app.run(debug=True, host='0.0.0.0', port=5000)
