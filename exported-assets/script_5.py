
# Create comprehensive CSS file - styles.css
styles_css = """/* Global Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    padding: 20px;
    line-height: 1.6;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    background: white;
    border-radius: 20px;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    overflow: hidden;
}

/* Header Styles */
header {
    background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
    color: white;
    padding: 40px 20px;
    text-align: center;
}

header h1 {
    font-size: 2.5em;
    margin-bottom: 10px;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
}

header p {
    font-size: 1.2em;
    opacity: 0.95;
}

/* Hero Section */
.hero-section {
    text-align: center;
    padding: 60px 20px;
    background: linear-gradient(to bottom, #f8f9fa, #ffffff);
}

.hero-section h2 {
    font-size: 2.2em;
    color: #333;
    margin-bottom: 20px;
}

.hero-section p {
    font-size: 1.1em;
    color: #666;
    margin-bottom: 30px;
}

/* Features Section */
.features {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 30px;
    padding: 40px 20px;
    background: #f8f9fa;
}

.feature-card {
    background: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    text-align: center;
}

.feature-card:hover {
    transform: translateY(-10px);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
}

.feature-card h3 {
    font-size: 1.5em;
    color: #4CAF50;
    margin-bottom: 15px;
}

.feature-card p {
    color: #666;
    font-size: 1em;
}

/* Form Styles */
.form-container {
    padding: 40px 20px;
    max-width: 800px;
    margin: 0 auto;
}

.form-group {
    margin-bottom: 25px;
}

.form-group label {
    display: block;
    font-weight: 600;
    color: #333;
    margin-bottom: 8px;
    font-size: 1.1em;
}

.form-group input,
.form-group select,
.form-group textarea {
    width: 100%;
    padding: 12px 15px;
    border: 2px solid #ddd;
    border-radius: 8px;
    font-size: 1em;
    transition: border-color 0.3s ease;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
    outline: none;
    border-color: #4CAF50;
}

/* Button Styles */
.button-group {
    display: flex;
    gap: 15px;
    justify-content: center;
    flex-wrap: wrap;
    margin-top: 30px;
}

.btn {
    padding: 15px 35px;
    border: none;
    border-radius: 25px;
    font-size: 1.1em;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    text-decoration: none;
    display: inline-block;
}

.btn-primary {
    background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
    color: white;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(76, 175, 80, 0.4);
}

.btn-secondary {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
}

.btn-secondary:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(118, 75, 162, 0.4);
}

/* Upload Section */
.upload-section {
    text-align: center;
    padding: 30px;
}

.upload-section h3 {
    font-size: 1.8em;
    color: #333;
    margin-bottom: 20px;
}

.upload-area {
    border: 3px dashed #4CAF50;
    border-radius: 15px;
    padding: 50px;
    margin: 20px 0;
    background: #f8fff9;
    cursor: pointer;
    transition: all 0.3s ease;
}

.upload-area:hover {
    background: #e8ffe9;
    border-color: #45a049;
}

.upload-placeholder {
    text-align: center;
}

.upload-icon {
    font-size: 4em;
    display: block;
    margin-bottom: 15px;
}

.upload-hint {
    color: #666;
    font-size: 0.9em;
    margin-top: 10px;
}

/* Analysis Section */
.analysis-section {
    padding: 30px;
    background: #f8f9fa;
    border-radius: 15px;
    margin-top: 30px;
}

.analysis-section h3 {
    font-size: 1.8em;
    color: #333;
    margin-bottom: 20px;
    text-align: center;
}

.analysis-card {
    background: white;
    padding: 25px;
    border-radius: 12px;
    box-shadow: 0 3px 10px rgba(0, 0, 0, 0.1);
    margin-bottom: 20px;
}

.analysis-card h4 {
    font-size: 1.4em;
    color: #4CAF50;
    margin-bottom: 20px;
    text-align: center;
}

.parameter-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
}

.parameter-item {
    display: flex;
    justify-content: space-between;
    padding: 12px;
    background: #f8f9fa;
    border-radius: 8px;
    border-left: 4px solid #4CAF50;
}

.param-label {
    font-weight: 600;
    color: #333;
}

.param-value {
    font-weight: 700;
    color: #4CAF50;
}

/* Results Container */
.results-container {
    padding: 40px 20px;
}

.user-summary,
.soil-summary {
    background: #f8f9fa;
    padding: 25px;
    border-radius: 12px;
    margin-bottom: 30px;
    box-shadow: 0 3px 10px rgba(0, 0, 0, 0.1);
}

.user-summary h3,
.soil-summary h3 {
    font-size: 1.6em;
    color: #4CAF50;
    margin-bottom: 15px;
    border-bottom: 2px solid #4CAF50;
    padding-bottom: 10px;
}

/* Crop Cards */
.crop-cards-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 25px;
    margin-top: 20px;
}

.crop-card {
    background: white;
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    border-top: 5px solid #4CAF50;
}

.crop-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
}

.crop-card h4 {
    font-size: 1.8em;
    color: #4CAF50;
    margin-bottom: 15px;
}

.crop-card .confidence {
    font-size: 1.2em;
    color: #667eea;
    font-weight: 600;
    margin-bottom: 15px;
}

.crop-card .description {
    color: #666;
    line-height: 1.8;
    margin-bottom: 15px;
}

.crop-card .parameters {
    background: #f8f9fa;
    padding: 15px;
    border-radius: 8px;
    margin-top: 15px;
}

.crop-card .parameters h5 {
    color: #333;
    margin-bottom: 10px;
}

.crop-card .parameters p {
    color: #666;
    font-size: 0.95em;
    margin: 5px 0;
}

/* Recommendations Section */
.recommendations-section {
    margin-top: 30px;
}

.recommendations-section h3 {
    font-size: 2em;
    color: #333;
    margin-bottom: 25px;
    text-align: center;
    border-bottom: 3px solid #4CAF50;
    padding-bottom: 15px;
}

/* Responsive Design */
@media (max-width: 768px) {
    header h1 {
        font-size: 2em;
    }

    .hero-section h2 {
        font-size: 1.8em;
    }

    .features {
        grid-template-columns: 1fr;
    }

    .button-group {
        flex-direction: column;
    }

    .btn {
        width: 100%;
    }

    .parameter-grid {
        grid-template-columns: 1fr;
    }

    .crop-cards-container {
        grid-template-columns: 1fr;
    }
}

/* Loading Animation */
.loading {
    display: inline-block;
    width: 20px;
    height: 20px;
    border: 3px solid rgba(76, 175, 80, 0.3);
    border-radius: 50%;
    border-top-color: #4CAF50;
    animation: spin 1s ease-in-out infinite;
}

@keyframes spin {
    to { transform: rotate(360deg); }
}

/* Success Message */
.success-message {
    background: #d4edda;
    color: #155724;
    padding: 15px;
    border-radius: 8px;
    border-left: 4px solid #28a745;
    margin: 20px 0;
}

/* Error Message */
.error-message {
    background: #f8d7da;
    color: #721c24;
    padding: 15px;
    border-radius: 8px;
    border-left: 4px solid #dc3545;
    margin: 20px 0;
}
"""

with open('styles.css', 'w', encoding='utf-8') as f:
    f.write(styles_css)

print("✓ styles.css created successfully")
