
# Create README.md with comprehensive documentation
readme_md = """# AI-Based Smart Farming System

## Overview
A comprehensive web-based application for intelligent crop recommendation using machine learning and environmental analysis. This system helps farmers make data-driven decisions about crop selection based on soil parameters and environmental conditions.

## Features
- **User Profile Management**: Collect and store farmer information including location, farm size, and soil type
- **Image-Based Soil Analysis**: Upload crop/soil images to generate soil parameter analysis
- **ML-Based Crop Recommendations**: Get personalized crop suggestions based on multiple parameters
- **Interactive Dashboard**: View detailed recommendations with suitability scores
- **Report Generation**: Download crop recommendation reports for future reference
- **Client-Side Database**: Store all data locally using browser localStorage

## System Architecture

### Frontend Components
- **HTML Pages**:
  - `index.html` - Homepage and landing page
  - `user-info.html` - User information collection form
  - `image-analysis.html` - Image upload and soil parameter analysis
  - `crop-recommendation.html` - Crop recommendation results display

- **CSS Styling**:
  - `styles.css` - Comprehensive styling for all pages

- **JavaScript Modules**:
  - `user-info.js` - User form validation and data storage
  - `image-analysis.js` - Image processing and parameter generation
  - `crop-recommendation.js` - ML-based crop recommendation logic
  - `database.js` - Client-side database management

### Backend Component
- **Python Script**:
  - `cropRecommendation.py` - Machine learning model for crop prediction

## Technology Stack
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Backend**: Python 3.x
- **Data Storage**: Browser localStorage
- **ML Model**: Custom rule-based recommendation system

## Installation & Setup

### Prerequisites
- Modern web browser (Chrome, Firefox, Safari, Edge)
- Python 3.7+ (for backend script)
- No additional frameworks or libraries required

### Quick Start

1. **Extract all files to a directory**
   ```bash
   mkdir smart-farming-system
   cd smart-farming-system
   # Place all files here
   ```

2. **Open the application**
   - Simply open `index.html` in your web browser
   - Or use a local server (recommended):
     ```bash
     # Python 3
     python -m http.server 8000
     
     # Then open: http://localhost:8000
     ```

3. **Run Python script (optional)**
   ```bash
   python cropRecommendation.py
   ```

## How to Use

### Step 1: User Registration
1. Click "Get Started" on the homepage
2. Fill in your personal and farm details:
   - Full Name
   - Age
   - Email Address
   - Phone Number
   - State and District
   - Farm Size (in acres)
   - Soil Type

### Step 2: Soil Analysis
1. Upload an image of your crop or soil
2. The system will automatically generate soil parameters:
   - pH Level
   - Water Availability
   - Nitrogen (N), Phosphorus (P), Potassium (K) levels
   - Temperature
   - Humidity
   - Rainfall

### Step 3: View Recommendations
1. Review your profile and soil parameters
2. See ranked crop recommendations with:
   - Suitability score (0-100%)
   - Crop description and benefits
   - Best growing season
   - Match score for each parameter

### Step 4: Download Report
- Click "Download Report" to save your recommendations as a text file

## Crop Database

The system recommends from the following crops:
- **Rice**: Kharif season, high water requirement
- **Wheat**: Rabi season, moderate water requirement
- **Maize**: Both seasons, versatile crop
- **Cotton**: Kharif season, cash crop
- **Chickpea**: Rabi season, pulse crop
- **Tomato**: Year-round with irrigation, high value

## Machine Learning Model

### Input Parameters (7 features)
1. Nitrogen (N) - kg/ha
2. Phosphorus (P) - kg/ha
3. Potassium (K) - kg/ha
4. Temperature - °C
5. Humidity - %
6. pH Level - 0-14 scale
7. Rainfall - mm

### Recommendation Algorithm
The system uses a weighted scoring algorithm:
- Each parameter is compared against ideal ranges for each crop
- Scores are calculated based on proximity to ideal values
- Weighted average determines overall suitability (0-100%)
- Crops are ranked by suitability score

### Suitability Levels
- **Highly Suitable**: 80-100%
- **Suitable**: 60-79%
- **Moderately Suitable**: 40-59%
- **Less Suitable**: 0-39%

## Data Storage

All data is stored locally in the browser using localStorage:
- **User Data**: `smartFarmingUserData`
- **Soil Analysis**: `smartFarmingSoilData`
- **Database**: `smartFarmingDB`

### Data Persistence
- Data persists across browser sessions
- No server or internet connection required
- Clear browser data to reset the application

## File Structure
```
smart-farming-system/
│
├── index.html                    # Homepage
├── user-info.html               # User information form
├── image-analysis.html          # Image upload and analysis
├── crop-recommendation.html     # Recommendation results
│
├── styles.css                   # Global styles
│
├── user-info.js                 # User form handler
├── image-analysis.js            # Image processing
├── crop-recommendation.js       # Recommendation logic
├── database.js                  # Database management
│
├── cropRecommendation.py        # Python ML model
│
└── README.md                    # This file
```

## Key Features Explained

### 1. No External Dependencies
- Pure HTML, CSS, and JavaScript
- No frameworks like React, Angular, or Vue
- No backend server required
- Works offline after initial load

### 2. Simulated Image Analysis
- Generates realistic soil parameters from uploaded images
- Uses randomization within realistic ranges
- No actual image processing (as per requirements)

### 3. Intelligent Recommendations
- Multi-parameter analysis
- Weighted scoring system
- Considers all 7 input parameters
- Provides detailed explanations

### 4. User-Friendly Interface
- Responsive design
- Modern gradient UI
- Clear navigation
- Interactive feedback

## Browser Compatibility
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Limitations
- Image analysis generates random values (not actual computer vision)
- Data stored locally (not synced across devices)
- No user authentication
- Single user at a time

## Future Enhancements
- Real image processing with TensorFlow.js
- Backend server with database
- User authentication system
- Historical data tracking
- Weather API integration
- Market price information
- Multi-language support

## Troubleshooting

### Issue: Page not loading properly
**Solution**: Ensure all files are in the same directory and use a local server

### Issue: Data not saving
**Solution**: Check browser localStorage is enabled and not full

### Issue: Recommendations not showing
**Solution**: Complete all previous steps (user info, then image analysis)

## Project Information
- **Project Type**: AI-Based Smart Farming System
- **Institution**: School of Computing, Department of AI & ML
- **Academic Year**: 2025-2026
- **Course**: Minor Project - 1

## License
Educational Project - All rights reserved

## Support
For issues or questions, please refer to the project documentation.

---

**Note**: This is a prototype system for educational purposes. For production use, implement proper image processing, backend infrastructure, and security measures.
"""

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_md)

print("✓ README.md created successfully")
