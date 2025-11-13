
# Create crop-recommendation.js (JavaScript for crop recommendation logic)
crop_recommendation_js = """// Crop Recommendation System
document.addEventListener('DOMContentLoaded', function() {
    // Load user and soil data
    loadProfileInformation();
    loadSoilInformation();
    generateCropRecommendations();
});

function loadProfileInformation() {
    const userData = JSON.parse(localStorage.getItem('smartFarmingUserData'));
    if (!userData) {
        window.location.href = 'user-info.html';
        return;
    }
    
    const profileInfo = document.getElementById('profileInfo');
    profileInfo.innerHTML = `
        <p><strong>Name:</strong> ${userData.fullName}</p>
        <p><strong>Age:</strong> ${userData.age} years</p>
        <p><strong>Location:</strong> ${userData.district}, ${userData.state}</p>
        <p><strong>Farm Size:</strong> ${userData.farmSize} acres</p>
        <p><strong>Soil Type:</strong> ${userData.soilType || 'Not specified'}</p>
    `;
}

function loadSoilInformation() {
    const soilData = JSON.parse(localStorage.getItem('smartFarmingSoilData'));
    if (!soilData) {
        window.location.href = 'image-analysis.html';
        return;
    }
    
    const soilInfo = document.getElementById('soilInfo');
    soilInfo.innerHTML = `
        <div class="parameter-grid">
            <div class="parameter-item">
                <span class="param-label">pH Level:</span>
                <span class="param-value">${soilData.pH}</span>
            </div>
            <div class="parameter-item">
                <span class="param-label">Water Availability:</span>
                <span class="param-value">${soilData.waterAvailability}</span>
            </div>
            <div class="parameter-item">
                <span class="param-label">Nitrogen (N):</span>
                <span class="param-value">${soilData.nitrogen} kg/ha</span>
            </div>
            <div class="parameter-item">
                <span class="param-label">Phosphorus (P):</span>
                <span class="param-value">${soilData.phosphorus} kg/ha</span>
            </div>
            <div class="parameter-item">
                <span class="param-label">Potassium (K):</span>
                <span class="param-value">${soilData.potassium} kg/ha</span>
            </div>
            <div class="parameter-item">
                <span class="param-label">Temperature:</span>
                <span class="param-value">${soilData.temperature}</span>
            </div>
            <div class="parameter-item">
                <span class="param-label">Humidity:</span>
                <span class="param-value">${soilData.humidity}</span>
            </div>
            <div class="parameter-item">
                <span class="param-label">Rainfall:</span>
                <span class="param-value">${soilData.rainfall}</span>
            </div>
        </div>
    `;
}

function generateCropRecommendations() {
    const soilData = JSON.parse(localStorage.getItem('smartFarmingSoilData'));
    
    // Extract numeric values
    const N = parseInt(soilData.nitrogen);
    const P = parseInt(soilData.phosphorus);
    const K = parseInt(soilData.potassium);
    const pH = parseFloat(soilData.pH);
    const temp = parseFloat(soilData.temperature);
    const humidity = parseFloat(soilData.humidity);
    const rainfall = parseFloat(soilData.rainfall);
    
    // Define crop database with ideal ranges
    const cropDatabase = {
        rice: {
            name: 'Rice',
            N: [60, 100], P: [35, 60], K: [35, 45],
            pH: [5.0, 7.0], temp: [20, 27], humidity: [80, 85], rainfall: [180, 300],
            description: 'Rice is suitable for clay, silty clay, and clay loam soils with high water requirements. It thrives in warm, humid climates.',
            benefits: 'High yield potential, staple food crop, good market demand',
            season: 'Kharif (Monsoon) season'
        },
        wheat: {
            name: 'Wheat',
            N: [70, 90], P: [40, 60], K: [30, 50],
            pH: [6.0, 7.5], temp: [15, 28], humidity: [50, 70], rainfall: [50, 100],
            description: 'Wheat grows well in all soils except heavy soil and requires moderate water. Best suited for cooler climates.',
            benefits: 'Versatile crop, high nutritional value, excellent storage life',
            season: 'Rabi (Winter) season'
        },
        maize: {
            name: 'Maize (Corn)',
            N: [75, 100], P: [45, 65], K: [35, 55],
            pH: [5.5, 7.0], temp: [18, 27], humidity: [55, 75], rainfall: [60, 110],
            description: 'Maize is versatile and can grow in various soil types with moderate rainfall. Requires well-drained soil.',
            benefits: 'Multi-purpose crop, good fodder value, industrial applications',
            season: 'Both Kharif and Rabi seasons'
        },
        cotton: {
            name: 'Cotton',
            N: [100, 130], P: [35, 55], K: [40, 60],
            pH: [6.0, 8.0], temp: [21, 30], humidity: [60, 80], rainfall: [50, 100],
            description: 'Cotton requires warm temperatures and well-drained soil. Ideal for black cotton soil regions.',
            benefits: 'High economic value, fiber crop, good market price',
            season: 'Kharif (Monsoon) season'
        },
        chickpea: {
            name: 'Chickpea',
            N: [30, 60], P: [55, 75], K: [60, 80],
            pH: [6.0, 7.5], temp: [20, 30], humidity: [60, 80], rainfall: [60, 100],
            description: 'Chickpea is a pulse crop suitable for cool climates with moderate rainfall. Improves soil fertility.',
            benefits: 'Nitrogen-fixing legume, high protein content, good rotation crop',
            season: 'Rabi (Winter) season'
        },
        tomato: {
            name: 'Tomato',
            N: [80, 110], P: [50, 70], K: [50, 70],
            pH: [6.0, 7.0], temp: [20, 30], humidity: [60, 80], rainfall: [60, 120],
            description: 'Tomato requires nutrient-rich soil and consistent watering. Can be grown in various climates.',
            benefits: 'High value crop, short duration, multiple harvests possible',
            season: 'Throughout the year with irrigation'
        }
    };
    
    // Calculate suitability scores
    const recommendations = [];
    
    for (const [key, crop] of Object.entries(cropDatabase)) {
        let score = 0;
        let maxScore = 7;
        
        // Check each parameter
        if (N >= crop.N[0] && N <= crop.N[1]) score++;
        if (P >= crop.P[0] && P <= crop.P[1]) score++;
        if (K >= crop.K[0] && K <= crop.K[1]) score++;
        if (pH >= crop.pH[0] && pH <= crop.pH[1]) score++;
        if (temp >= crop.temp[0] && temp <= crop.temp[1]) score++;
        if (humidity >= crop.humidity[0] && humidity <= crop.humidity[1]) score++;
        if (rainfall >= crop.rainfall[0] && rainfall <= crop.rainfall[1]) score++;
        
        const confidence = ((score / maxScore) * 100).toFixed(1);
        
        recommendations.push({
            ...crop,
            score: score,
            confidence: confidence,
            suitability: getSuitabilityLevel(confidence)
        });
    }
    
    // Sort by score (descending)
    recommendations.sort((a, b) => b.score - a.score);
    
    // Display recommendations
    displayRecommendations(recommendations);
}

function getSuitabilityLevel(confidence) {
    if (confidence >= 80) return 'Highly Suitable';
    if (confidence >= 60) return 'Suitable';
    if (confidence >= 40) return 'Moderately Suitable';
    return 'Less Suitable';
}

function displayRecommendations(recommendations) {
    const container = document.getElementById('cropRecommendations');
    container.innerHTML = '';
    
    recommendations.forEach((crop, index) => {
        const cardDiv = document.createElement('div');
        cardDiv.className = 'crop-card';
        
        // Add ranking badge
        let rankBadge = '';
        if (index === 0) rankBadge = '🥇 ';
        else if (index === 1) rankBadge = '🥈 ';
        else if (index === 2) rankBadge = '🥉 ';
        
        cardDiv.innerHTML = `
            <h4>${rankBadge}${crop.name}</h4>
            <p class="confidence">Suitability: ${crop.suitability} (${crop.confidence}%)</p>
            <p class="description">${crop.description}</p>
            <div class="parameters">
                <h5>Key Information:</h5>
                <p><strong>Benefits:</strong> ${crop.benefits}</p>
                <p><strong>Best Season:</strong> ${crop.season}</p>
                <p><strong>Match Score:</strong> ${crop.score}/7 parameters</p>
            </div>
        `;
        
        container.appendChild(cardDiv);
    });
}

function downloadReport() {
    const userData = JSON.parse(localStorage.getItem('smartFarmingUserData'));
    const soilData = JSON.parse(localStorage.getItem('smartFarmingSoilData'));
    
    let reportContent = `AI-BASED SMART FARMING - CROP RECOMMENDATION REPORT\\n`;
    reportContent += `Generated on: ${new Date().toLocaleString()}\\n\\n`;
    reportContent += `=== USER INFORMATION ===\\n`;
    reportContent += `Name: ${userData.fullName}\\n`;
    reportContent += `Location: ${userData.district}, ${userData.state}\\n`;
    reportContent += `Farm Size: ${userData.farmSize} acres\\n\\n`;
    reportContent += `=== SOIL PARAMETERS ===\\n`;
    reportContent += `pH Level: ${soilData.pH}\\n`;
    reportContent += `Nitrogen (N): ${soilData.nitrogen} kg/ha\\n`;
    reportContent += `Phosphorus (P): ${soilData.phosphorus} kg/ha\\n`;
    reportContent += `Potassium (K): ${soilData.potassium} kg/ha\\n`;
    reportContent += `Temperature: ${soilData.temperature}\\n`;
    reportContent += `Humidity: ${soilData.humidity}\\n`;
    reportContent += `Rainfall: ${soilData.rainfall}\\n\\n`;
    reportContent += `=== CROP RECOMMENDATIONS ===\\n`;
    reportContent += `Please refer to the website for detailed recommendations.\\n`;
    
    // Create and download file
    const blob = new Blob([reportContent], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'crop-recommendation-report.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
    
    alert('Report downloaded successfully!');
}
"""

with open('crop-recommendation.js', 'w', encoding='utf-8') as f:
    f.write(crop_recommendation_js)

print("✓ crop-recommendation.js created successfully")
