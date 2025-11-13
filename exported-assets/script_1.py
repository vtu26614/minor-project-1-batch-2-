
# Create the main HTML file - index.html (Homepage/Login)
index_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI-Based Smart Farming System</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="container">
        <header>
            <h1>🌾 AI-Based Smart Farming System</h1>
            <p>Revolutionizing Agriculture with Intelligent Crop Recommendations</p>
        </header>
        
        <div class="hero-section">
            <h2>Welcome to Smart Farming</h2>
            <p>Get personalized crop recommendations based on your soil and environmental conditions</p>
            <div class="button-group">
                <button onclick="window.location.href='user-info.html'" class="btn btn-primary">Get Started</button>
                <button onclick="window.location.href='about.html'" class="btn btn-secondary">Learn More</button>
            </div>
        </div>
        
        <div class="features">
            <div class="feature-card">
                <h3>📊 Data-Driven Insights</h3>
                <p>Make informed decisions based on scientific analysis</p>
            </div>
            <div class="feature-card">
                <h3>🌱 Crop Recommendation</h3>
                <p>Get the best crop suggestions for your farm</p>
            </div>
            <div class="feature-card">
                <h3>🖼️ Image Analysis</h3>
                <p>Upload crop images for instant analysis</p>
            </div>
        </div>
    </div>
</body>
</html>"""

# Save to file
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)

print("✓ index.html created successfully")
