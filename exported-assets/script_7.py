
# Create image-analysis.js (JavaScript for image upload and analysis)
image_analysis_js = """// Image Analysis Handler
document.addEventListener('DOMContentLoaded', function() {
    const imageInput = document.getElementById('imageInput');
    const uploadArea = document.getElementById('uploadArea');
    const previewImage = document.getElementById('previewImage');
    const analysisSection = document.getElementById('analysisSection');
    
    // Check if user data exists
    checkUserData();
    
    // Handle file input change
    imageInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        if (file) {
            handleImageUpload(file);
        }
    });
    
    // Handle drag and drop
    uploadArea.addEventListener('dragover', function(e) {
        e.preventDefault();
        uploadArea.style.background = '#e8ffe9';
    });
    
    uploadArea.addEventListener('dragleave', function(e) {
        e.preventDefault();
        uploadArea.style.background = '#f8fff9';
    });
    
    uploadArea.addEventListener('drop', function(e) {
        e.preventDefault();
        uploadArea.style.background = '#f8fff9';
        
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            handleImageUpload(file);
        } else {
            alert('Please upload a valid image file');
        }
    });
});

function checkUserData() {
    const userData = localStorage.getItem('smartFarmingUserData');
    if (!userData) {
        if (confirm('Please provide your information first. Redirect to user information page?')) {
            window.location.href = 'user-info.html';
        }
    }
}

function handleImageUpload(file) {
    const reader = new FileReader();
    
    reader.onload = function(e) {
        const previewImage = document.getElementById('previewImage');
        const uploadPlaceholder = document.querySelector('.upload-placeholder');
        
        // Show preview
        previewImage.src = e.target.result;
        previewImage.style.display = 'block';
        uploadPlaceholder.style.display = 'none';
        
        // Simulate image analysis (generate random values)
        setTimeout(() => {
            analyzeImage(file.name);
        }, 1500);
    };
    
    reader.readAsDataURL(file);
}

function analyzeImage(fileName) {
    // Generate random values for soil parameters (simulating AI analysis)
    const analysisData = {
        pH: (Math.random() * (8.0 - 5.0) + 5.0).toFixed(2),
        waterAvailability: (Math.random() * (90 - 40) + 40).toFixed(1) + '%',
        nitrogen: Math.floor(Math.random() * (120 - 40) + 40),
        phosphorus: Math.floor(Math.random() * (80 - 30) + 30),
        potassium: Math.floor(Math.random() * (80 - 30) + 30),
        temperature: (Math.random() * (35 - 15) + 15).toFixed(1) + '°C',
        humidity: (Math.random() * (90 - 50) + 50).toFixed(1) + '%',
        rainfall: (Math.random() * (300 - 50) + 50).toFixed(1) + 'mm',
        imageName: fileName,
        timestamp: new Date().toISOString()
    };
    
    // Display analysis results
    displayAnalysisResults(analysisData);
    
    // Store analysis data
    localStorage.setItem('smartFarmingSoilData', JSON.stringify(analysisData));
}

function displayAnalysisResults(data) {
    document.getElementById('phValue').textContent = data.pH;
    document.getElementById('waterValue').textContent = data.waterAvailability;
    document.getElementById('nitrogenValue').textContent = data.nitrogen + ' kg/ha';
    document.getElementById('phosphorusValue').textContent = data.phosphorus + ' kg/ha';
    document.getElementById('potassiumValue').textContent = data.potassium + ' kg/ha';
    document.getElementById('temperatureValue').textContent = data.temperature;
    document.getElementById('humidityValue').textContent = data.humidity;
    document.getElementById('rainfallValue').textContent = data.rainfall;
    
    // Show analysis section
    document.getElementById('analysisSection').style.display = 'block';
    
    // Scroll to results
    document.getElementById('analysisSection').scrollIntoView({ behavior: 'smooth' });
}

function proceedToCropRecommendation() {
    const soilData = localStorage.getItem('smartFarmingSoilData');
    if (!soilData) {
        alert('Please analyze an image first');
        return;
    }
    
    window.location.href = 'crop-recommendation.html';
}

function resetAnalysis() {
    const previewImage = document.getElementById('previewImage');
    const uploadPlaceholder = document.querySelector('.upload-placeholder');
    const analysisSection = document.getElementById('analysisSection');
    const imageInput = document.getElementById('imageInput');
    
    // Reset display
    previewImage.style.display = 'none';
    uploadPlaceholder.style.display = 'block';
    analysisSection.style.display = 'none';
    imageInput.value = '';
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
"""

with open('image-analysis.js', 'w', encoding='utf-8') as f:
    f.write(image_analysis_js)

print("✓ image-analysis.js created successfully")
