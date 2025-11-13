
# Create crop-recommendation.html (Crop Recommendation Results Page)
crop_recommendation_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Crop Recommendations - Smart Farming</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="container">
        <header>
            <h1>🌱 Crop Recommendations</h1>
            <p>Based on your soil and environmental conditions</p>
        </header>
        
        <div class="results-container">
            <div class="user-summary" id="userSummary">
                <h3>Your Profile</h3>
                <div id="profileInfo"></div>
            </div>
            
            <div class="soil-summary" id="soilSummary">
                <h3>Soil & Environmental Parameters</h3>
                <div id="soilInfo"></div>
            </div>
            
            <div class="recommendations-section">
                <h3>Recommended Crops</h3>
                <div id="cropRecommendations" class="crop-cards-container">
                    <!-- Crop recommendations will be inserted here by JavaScript -->
                </div>
            </div>
            
            <div class="button-group">
                <button onclick="downloadReport()" class="btn btn-primary">
                    Download Report
                </button>
                <button onclick="window.location.href='image-analysis.html'" class="btn btn-secondary">
                    New Analysis
                </button>
                <button onclick="window.location.href='index.html'" class="btn btn-secondary">
                    Back to Home
                </button>
            </div>
        </div>
    </div>
    
    <script src="crop-recommendation.js"></script>
</body>
</html>"""

with open('crop-recommendation.html', 'w', encoding='utf-8') as f:
    f.write(crop_recommendation_html)

print("✓ crop-recommendation.html created successfully")
