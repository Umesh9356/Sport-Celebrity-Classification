  const dropZone   = document.getElementById('drop-zone');
  const fileInput  = document.getElementById('file-input');
  const browseLink = document.getElementById('browse-link');
  const previewWrap= document.getElementById('preview-wrap');
  const previewImg = document.getElementById('preview-img');
  const fileNameBadge = document.getElementById('file-name-badge');
  const removeBtn  = document.getElementById('remove-btn');
  const uploadBtn  = document.getElementById('upload-btn');
  const errorMsg   = document.getElementById('error-msg');
  const resultBox  = document.getElementById('result-box');
  const resultLabel= document.getElementById('result-label');
  const confBar    = document.getElementById('conf-bar');
  const confVal    = document.getElementById('conf-val');
  const predsList  = document.getElementById('predictions-list');

  let selectedFile = null;
console.log("Hello World -----------------")
  // ---- Drag & Drop ----
  dropZone.addEventListener('dragover', e => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
  });

  dropZone.addEventListener('dragleave', () => dropZone.classList.remove('drag-over'));

  dropZone.addEventListener('drop', e => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
    const file = e.dataTransfer.files[0];
    if (file && file.type.startsWith('image/')) loadFile(file);
    else showError('Please drop a valid image file.');
  });

  dropZone.addEventListener('click', () => fileInput.click());
  browseLink.addEventListener('click', e => { e.stopPropagation(); fileInput.click(); });

  fileInput.addEventListener('change', () => {
    if (fileInput.files[0]) loadFile(fileInput.files[0]);
  });

  removeBtn.addEventListener('click', resetAll);

  function loadFile(file) {
    selectedFile = file;
    const reader = new FileReader();
    reader.onload = e => {
      previewImg.src = e.target.result;
      previewWrap.style.display = 'block';
      fileNameBadge.textContent = file.name;
      uploadBtn.disabled = false;
      hideError();
      resultBox.style.display = 'none';
    };
    reader.readAsDataURL(file);
  }

  function resetAll() {
    selectedFile = null;
    fileInput.value = '';
    previewWrap.style.display = 'none';
    previewImg.src = '';
    uploadBtn.disabled = true;
    resultBox.style.display = 'none';
    hideError();
  }

  // ---- Upload ----
  uploadBtn.addEventListener('click', async () => {
    if (!selectedFile) return;
    setLoading(true);
    hideError();
    resultBox.style.display = 'none';

    const formData = new FormData();
    formData.append('image', selectedFile);

    try {
      const response = await fetch('/predict', {   // <-- your Flask endpoint
        method: 'POST',
        body: formData
      });

      if (!response.ok) throw new Error(`Server error: ${response.status}`);
      const data = await response.json();

      showResult(data);
    } catch (err) {
      showError(err.message || 'Something went wrong. Is the Flask server running?');
    } finally {
      setLoading(false);
    }
  });


  function showResult(data) {
   const label = data.label || 'Unknown';
   resultLabel.textContent = "This Is Image Of "+ label;
   resultBox.style.display = 'block'
  }

  function setLoading(on) {
    uploadBtn.disabled = on;
    if (on) {
      uploadBtn.innerHTML = `<div class="spinner"></div> Classifying…`;
    } else {
      uploadBtn.innerHTML = `
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
        </svg>
        Classify Image`;
    }
  }

  function showError(msg) {
    errorMsg.textContent = '⚠ ' + msg;
    errorMsg.style.display = 'block';
  }

  function hideError() { errorMsg.style.display = 'none'; }
