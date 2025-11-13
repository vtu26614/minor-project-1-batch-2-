
# Create image-analysis.html (Image Upload and Analysis Page)
image_analysis_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Soil & Crop Image Analysis - Smart Farming</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="container">
        <header>
            <h1>🖼️ Soil & Crop Image Analysis</h1>
            <p>Upload an image of your crop or soil for instant analysis</p>
        </header>
        
        <div class="form-container">
            <div class="upload-section">
                <h3>Upload Crop/Soil Image</h3>
                <div class="upload-area" id="uploadArea">
                    <input type="file" id="imageInput" accept="image/*" style="display: none;">
                    <div class="upload-placeholder">
                        <span class="upload-icon">📷</span>
                        <p>Click to upload or drag and drop</p>
                        <p class="upload-hint">Supported formats: JPG, PNG, JPEG</p>
                    </div>
                    <img id="previewImage" style="display: none; max-width: 100%; border-radius: 8px;">
                </div>
                <button onclick="document.getElementById('imageInput').click()" 
                        class="btn btn-secondary">Choose Image</button>
            </div>
            
            <div class="analysis-section" id="analysisSection" style="display: none;">
                <h3>📊 Analysis Results</h3>
                <div class="analysis-card">
                    <h4>Soil Parameters (AI-Generated)</h4>
                    <div class="parameter-grid">
                        <div class="parameter-item">
                            <span class="param-label">pH Level:</span>
                            <span class="param-value" id="phValue">-</span>
                        </div>
                        <div class="parameter-item">
                            <span class="param-label">Water Availability:</span>
                            <span class="param-value" id="waterValue">-</span>
                        </div>
                        <div class="parameter-item">
                            <span class="param-label">Nitrogen (N):</span>
                            <span class="param-value" id="nitrogenValue">-</span>
                        </div>
                        <div class="parameter-item">
                            <span class="param-label">Phosphorus (P):</span>
                            <span class="param-value" id="phosphorusValue">-</span>
                        </div>
                        <div class="parameter-item">
                            <span class="param-label">Potassium (K):</span>
                            <span class="param-value" id="potassiumValue">-</span>
                        </div>
                        <div class="parameter-item">
                            <span class="param-label">Temperature:</span>
                            <span class="param-value" id="temperatureValue">-</span>
                        </div>
                        <div class="parameter-item">
                            <span class="param-label">Humidity:</span>
                            <span class="param-value" id="humidityValue">-</span>
                        </div>
                        <div class="parameter-item">
                            <span class="param-label">Rainfall:</span>
                            <span class="param-value" id="rainfallValue">-</span>
                        </div>
                    </div>
                </div>
                
                <div class="button-group">
                    <button onclick="proceedToCropRecommendation()" class="btn btn-primary">
                        Get Crop Recommendations
                    </button>
                    <button onclick="resetAnalysis()" class="btn btn-secondary">
                        Analyze Another Image
                    </button>
                </div>
            </div>
        </div>
    </div>
    
    <script src="image-analysis.js"></script>
</body>
</html>"""

with open('image-analysis.html', 'w', encoding='utf-8') as f:
    f.write(image_analysis_html)

print("✓ image-analysis.html created successfully")
