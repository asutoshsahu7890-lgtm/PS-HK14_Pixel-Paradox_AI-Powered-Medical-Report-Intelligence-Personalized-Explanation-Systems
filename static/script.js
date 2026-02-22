let selectedFile = null;
let audioFile = null;

// Handle file selection
document.getElementById('fileInput').addEventListener('change', function(e) {
  const file = e.target.files[0];
  if (file) {
    selectedFile = file;
    document.getElementById('fileName').textContent = '📄 ' + file.name;
  }
});

// Analyze report function
async function analyzeReport() {
  if (!selectedFile) {
    alert('Please select a file first!');
    return;
  }

  // Age and gender will be auto-detected from the report
  const age = ""; // Not needed - auto-detected
  const gender = ""; // Not needed - auto-detected
  const language = document.getElementById('language').value;

  // Show loading
  document.getElementById('loading').style.display = 'block';
  document.getElementById('results').style.display = 'none';

  const formData = new FormData();
  formData.append('file', selectedFile);
  formData.append('age', age);
  formData.append('gender', gender);
  formData.append('language', language);

  try {
    const response = await fetch('/analyze', {
      method: 'POST',
      body: formData
    });

    const data = await response.json();

    document.getElementById('loading').style.display = 'none';

    if (data.success) {
      // Store results in sessionStorage for results.html
      sessionStorage.setItem('medicalResults', JSON.stringify(data));
      
      // Display results on current page
      displayResults(data.results);
      
      // Show disclaimer
      document.getElementById('disclaimer').textContent = data.disclaimer;
      
      // Store audio file
      audioFile = data.audio;
      if (audioFile) {
        document.getElementById('playAudioBtn').style.display = 'block';
      }
      
      // Show results section
      document.getElementById('results').style.display = 'block';
      
      // Redirect to results page for detailed analysis
      window.location.href = '/results.html';
    } else {
      alert('Error: ' + data.error);
    }
  } catch (error) {
    document.getElementById('loading').style.display = 'none';
    alert('Error analyzing report: ' + error.message);
  }
}

// Display results on page
function displayResults(results) {
  const resultsList = document.getElementById('resultsList');
  resultsList.innerHTML = '';

  results.forEach(item => {
    const div = document.createElement('div');
    div.className = 'result-item ' + item.status.toLowerCase();
    div.innerHTML = `
      <div class="result-name">${item.test}: 
        <span class="result-value ${item.status.toLowerCase()}">${item.value}</span>
        <span class="badge ${item.status.toLowerCase()}">${item.status}</span>
      </div>
      <p>${item.explanation}</p>
    `;
    resultsList.appendChild(div);
  });
}

// Play audio explanation
function playAudio() {
  if (audioFile) {
    const audio = new Audio('/static/' + audioFile);
    audio.play();
  }
}
