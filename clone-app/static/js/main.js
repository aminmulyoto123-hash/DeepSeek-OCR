// DOM Elements
const uploadBox = document.getElementById('uploadBox');
const fileInput = document.getElementById('fileInput');
const processBtn = document.getElementById('processBtn');
const ocrMode = document.getElementById('ocrMode');
const previewSection = document.getElementById('previewSection');
const imagePreview = document.getElementById('imagePreview');
const resultSection = document.getElementById('resultSection');
const resultText = document.getElementById('resultText');
const copyBtn = document.getElementById('copyBtn');
const statusBadge = document.getElementById('statusText');

let selectedFile = null;

// Check system status on load
async function checkStatus() {
    try {
        const response = await fetch('/api/status');
        const data = await response.json();

        if (data.model_loaded) {
            statusBadge.textContent = 'Model Loaded - Ready';
            document.querySelector('.status-dot').style.background = '#10b981';
        } else {
            statusBadge.textContent = 'Demo Mode - Model Not Loaded';
            document.querySelector('.status-dot').style.background = '#f59e0b';
        }
    } catch (error) {
        statusBadge.textContent = 'Error - Cannot Connect';
        document.querySelector('.status-dot').style.background = '#ef4444';
    }
}

// Initialize
checkStatus();

// Upload box click handler
uploadBox.addEventListener('click', () => {
    fileInput.click();
});

// File input change handler
fileInput.addEventListener('change', (e) => {
    handleFileSelect(e.target.files[0]);
});

// Drag and drop handlers
uploadBox.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadBox.classList.add('dragover');
});

uploadBox.addEventListener('dragleave', () => {
    uploadBox.classList.remove('dragover');
});

uploadBox.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadBox.classList.remove('dragover');

    const file = e.dataTransfer.files[0];
    handleFileSelect(file);
});

// Handle file selection
function handleFileSelect(file) {
    if (!file) return;

    // Validate file type
    const validTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/gif', 'image/bmp', 'application/pdf'];
    if (!validTypes.includes(file.type)) {
        alert('Tipe file tidak valid. Gunakan: JPG, PNG, GIF, BMP, atau PDF');
        return;
    }

    // Validate file size (16MB)
    if (file.size > 16 * 1024 * 1024) {
        alert('Ukuran file terlalu besar. Maksimal 16MB');
        return;
    }

    selectedFile = file;

    // Show preview for images
    if (file.type.startsWith('image/')) {
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            previewSection.hidden = false;
        };
        reader.readAsDataURL(file);
    } else {
        previewSection.hidden = true;
    }

    // Update upload box
    uploadBox.querySelector('.upload-content').innerHTML = `
        <div class="upload-icon">✅</div>
        <h3>File Dipilih</h3>
        <p>${file.name}</p>
        <p class="file-info">${formatFileSize(file.size)}</p>
    `;

    // Enable process button
    processBtn.disabled = false;

    // Hide previous results
    resultSection.hidden = true;
}

// Format file size
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// Process OCR
processBtn.addEventListener('click', async () => {
    if (!selectedFile) return;

    // Show loading state
    const btnText = processBtn.querySelector('.btn-text');
    const btnLoader = processBtn.querySelector('.btn-loader');

    btnText.hidden = true;
    btnLoader.hidden = false;
    processBtn.disabled = true;

    // Prepare form data
    const formData = new FormData();
    formData.append('file', selectedFile);
    formData.append('mode', ocrMode.value);

    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            // Show result
            resultSection.hidden = false;

            if (data.result.error) {
                resultText.textContent = `Error: ${data.result.error}`;
            } else if (data.result.text) {
                resultText.textContent = data.result.text;
            } else {
                resultText.textContent = 'OCR berhasil, namun tidak ada teks yang ditemukan.';
            }

            // Scroll to result
            resultSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
        } else {
            alert(`Error: ${data.error || 'Terjadi kesalahan'}`);
        }
    } catch (error) {
        alert(`Error: ${error.message}`);
    } finally {
        // Reset button state
        btnText.hidden = false;
        btnLoader.hidden = true;
        processBtn.disabled = false;
    }
});

// Copy result to clipboard
copyBtn.addEventListener('click', () => {
    const text = resultText.textContent;

    // Modern clipboard API
    if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(() => {
            showCopyFeedback();
        }).catch(err => {
            console.error('Failed to copy:', err);
            fallbackCopyTextToClipboard(text);
        });
    } else {
        // Fallback for older browsers
        fallbackCopyTextToClipboard(text);
    }
});

// Fallback copy method
function fallbackCopyTextToClipboard(text) {
    const textArea = document.createElement('textarea');
    textArea.value = text;
    textArea.style.position = 'fixed';
    textArea.style.left = '-999999px';
    document.body.appendChild(textArea);
    textArea.focus();
    textArea.select();

    try {
        document.execCommand('copy');
        showCopyFeedback();
    } catch (err) {
        console.error('Fallback copy failed:', err);
        alert('Gagal menyalin teks');
    }

    document.body.removeChild(textArea);
}

// Show copy feedback
function showCopyFeedback() {
    const originalText = copyBtn.textContent;
    copyBtn.textContent = '✓ Tersalin!';
    copyBtn.style.background = '#10b981';

    setTimeout(() => {
        copyBtn.textContent = originalText;
        copyBtn.style.background = '';
    }, 2000);
}

// Reset form
function resetForm() {
    selectedFile = null;
    fileInput.value = '';
    processBtn.disabled = true;
    previewSection.hidden = true;
    resultSection.hidden = true;

    uploadBox.querySelector('.upload-content').innerHTML = `
        <div class="upload-icon">📁</div>
        <h3>Upload Gambar atau PDF</h3>
        <p>Klik atau drag & drop file di sini</p>
        <p class="file-info">Format: JPG, PNG, GIF, BMP, PDF (Max 16MB)</p>
    `;
}

// Handle errors globally
window.addEventListener('error', (e) => {
    console.error('Global error:', e.error);
});

// Show instructions on first visit
if (!localStorage.getItem('visited')) {
    localStorage.setItem('visited', 'true');
    console.log('Welcome to DeepSeek OCR Clone!');
}
