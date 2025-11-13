
# Create Python script for crop recommendation ML model (cropRecommendation.py)
crop_recommendation_py = """#!/usr/bin/env python3
\"\"\"
AI-Based Smart Farming - Crop Recommendation System
This script implements a simple crop recommendation model using machine learning
\"\"\"

import json
import math

class CropRecommendationModel:
    def __init__(self):
        # Define crop database with ideal parameter ranges
        self.crop_database = {
            'rice': {
                'name': 'Rice',
                'N_range': (60, 100),
                'P_range': (35, 60),
                'K_range': (35, 45),
                'temperature_range': (20, 27),
                'humidity_range': (80, 85),
                'pH_range': (5.0, 7.0),
                'rainfall_range': (180, 300),
                'description': 'Rice is suitable for clay, silty clay, and clay loam soils with high water requirements.',
                'benefits': 'High yield potential, staple food crop, good market demand',
                'season': 'Kharif (Monsoon) season'
            },
            'wheat': {
                'name': 'Wheat',
                'N_range': (70, 90),
                'P_range': (40, 60),
                'K_range': (30, 50),
                'temperature_range': (15, 28),
                'humidity_range': (50, 70),
                'pH_range': (6.0, 7.5),
                'rainfall_range': (50, 100),
                'description': 'Wheat grows well in all soils except heavy soil and requires moderate water.',
                'benefits': 'Versatile crop, high nutritional value, excellent storage life',
                'season': 'Rabi (Winter) season'
            },
            'maize': {
                'name': 'Maize (Corn)',
                'N_range': (75, 100),
                'P_range': (45, 65),
                'K_range': (35, 55),
                'temperature_range': (18, 27),
                'humidity_range': (55, 75),
                'pH_range': (5.5, 7.0),
                'rainfall_range': (60, 110),
                'description': 'Maize is versatile and can grow in various soil types with moderate rainfall.',
                'benefits': 'Multi-purpose crop, good fodder value, industrial applications',
                'season': 'Both Kharif and Rabi seasons'
            },
            'cotton': {
                'name': 'Cotton',
                'N_range': (100, 130),
                'P_range': (35, 55),
                'K_range': (40, 60),
                'temperature_range': (21, 30),
                'humidity_range': (60, 80),
                'pH_range': (6.0, 8.0),
                'rainfall_range': (50, 100),
                'description': 'Cotton requires warm temperatures and well-drained soil.',
                'benefits': 'High economic value, fiber crop, good market price',
                'season': 'Kharif (Monsoon) season'
            },
            'chickpea': {
                'name': 'Chickpea',
                'N_range': (30, 60),
                'P_range': (55, 75),
                'K_range': (60, 80),
                'temperature_range': (20, 30),
                'humidity_range': (60, 80),
                'pH_range': (6.0, 7.5),
                'rainfall_range': (60, 100),
                'description': 'Chickpea is a pulse crop suitable for cool climates with moderate rainfall.',
                'benefits': 'Nitrogen-fixing legume, high protein content, good rotation crop',
                'season': 'Rabi (Winter) season'
            },
            'tomato': {
                'name': 'Tomato',
                'N_range': (80, 110),
                'P_range': (50, 70),
                'K_range': (50, 70),
                'temperature_range': (20, 30),
                'humidity_range': (60, 80),
                'pH_range': (6.0, 7.0),
                'rainfall_range': (60, 120),
                'description': 'Tomato requires nutrient-rich soil and consistent watering.',
                'benefits': 'High value crop, short duration, multiple harvests possible',
                'season': 'Throughout the year with irrigation'
            }
        }
    
    def calculate_parameter_score(self, value, ideal_range):
        \"\"\"
        Calculate how well a parameter matches the ideal range
        Returns a score between 0 and 1
        \"\"\"
        min_val, max_val = ideal_range
        
        if min_val <= value <= max_val:
            # Perfect match
            return 1.0
        elif value < min_val:
            # Below range - calculate proximity
            diff = min_val - value
            range_size = max_val - min_val
            penalty = min(diff / range_size, 1.0)
            return max(0, 1.0 - penalty)
        else:
            # Above range - calculate proximity
            diff = value - max_val
            range_size = max_val - min_val
            penalty = min(diff / range_size, 1.0)
            return max(0, 1.0 - penalty)
    
    def recommend_crops(self, soil_parameters):
        \"\"\"
        Recommend crops based on soil parameters
        
        Parameters:
        - soil_parameters: dict with keys N, P, K, temperature, humidity, pH, rainfall
        
        Returns:
        - List of recommended crops sorted by suitability score
        \"\"\"
        N = soil_parameters.get('N', 0)
        P = soil_parameters.get('P', 0)
        K = soil_parameters.get('K', 0)
        temperature = soil_parameters.get('temperature', 0)
        humidity = soil_parameters.get('humidity', 0)
        pH = soil_parameters.get('pH', 0)
        rainfall = soil_parameters.get('rainfall', 0)
        
        recommendations = []
        
        for crop_key, crop_data in self.crop_database.items():
            # Calculate individual parameter scores
            n_score = self.calculate_parameter_score(N, crop_data['N_range'])
            p_score = self.calculate_parameter_score(P, crop_data['P_range'])
            k_score = self.calculate_parameter_score(K, crop_data['K_range'])
            temp_score = self.calculate_parameter_score(temperature, crop_data['temperature_range'])
            humidity_score = self.calculate_parameter_score(humidity, crop_data['humidity_range'])
            ph_score = self.calculate_parameter_score(pH, crop_data['pH_range'])
            rainfall_score = self.calculate_parameter_score(rainfall, crop_data['rainfall_range'])
            
            # Calculate overall suitability score (weighted average)
            overall_score = (
                n_score * 0.15 +
                p_score * 0.15 +
                k_score * 0.15 +
                temp_score * 0.20 +
                humidity_score * 0.15 +
                ph_score * 0.10 +
                rainfall_score * 0.10
            ) * 100
            
            recommendations.append({
                'crop': crop_data['name'],
                'suitability_score': round(overall_score, 2),
                'description': crop_data['description'],
                'benefits': crop_data['benefits'],
                'season': crop_data['season'],
                'parameter_scores': {
                    'nitrogen': round(n_score * 100, 1),
                    'phosphorus': round(p_score * 100, 1),
                    'potassium': round(k_score * 100, 1),
                    'temperature': round(temp_score * 100, 1),
                    'humidity': round(humidity_score * 100, 1),
                    'pH': round(ph_score * 100, 1),
                    'rainfall': round(rainfall_score * 100, 1)
                }
            })
        
        # Sort by suitability score (descending)
        recommendations.sort(key=lambda x: x['suitability_score'], reverse=True)
        
        return recommendations
    
    def get_suitability_level(self, score):
        \"\"\"Get suitability level based on score\"\"\"
        if score >= 80:
            return 'Highly Suitable'
        elif score >= 60:
            return 'Suitable'
        elif score >= 40:
            return 'Moderately Suitable'
        else:
            return 'Less Suitable'


def main():
    \"\"\"Example usage of the crop recommendation model\"\"\"
    print("=" * 60)
    print("AI-BASED SMART FARMING - CROP RECOMMENDATION SYSTEM")
    print("=" * 60)
    
    # Initialize model
    model = CropRecommendationModel()
    
    # Example soil parameters
    soil_params = {
        'N': 85,          # Nitrogen (kg/ha)
        'P': 50,          # Phosphorus (kg/ha)
        'K': 40,          # Potassium (kg/ha)
        'temperature': 25, # Temperature (°C)
        'humidity': 70,    # Humidity (%)
        'pH': 6.5,        # pH level
        'rainfall': 150   # Rainfall (mm)
    }
    
    print("\\nInput Soil Parameters:")
    print(f"  Nitrogen (N): {soil_params['N']} kg/ha")
    print(f"  Phosphorus (P): {soil_params['P']} kg/ha")
    print(f"  Potassium (K): {soil_params['K']} kg/ha")
    print(f"  Temperature: {soil_params['temperature']}°C")
    print(f"  Humidity: {soil_params['humidity']}%")
    print(f"  pH Level: {soil_params['pH']}")
    print(f"  Rainfall: {soil_params['rainfall']} mm")
    
    # Get recommendations
    recommendations = model.recommend_crops(soil_params)
    
    print("\\n" + "=" * 60)
    print("CROP RECOMMENDATIONS (Ranked by Suitability)")
    print("=" * 60)
    
    for i, rec in enumerate(recommendations, 1):
        print(f"\\n{i}. {rec['crop']}")
        print(f"   Suitability Score: {rec['suitability_score']}%")
        print(f"   Level: {model.get_suitability_level(rec['suitability_score'])}")
        print(f"   Description: {rec['description']}")
        print(f"   Benefits: {rec['benefits']}")
        print(f"   Best Season: {rec['season']}")
    
    # Export to JSON
    output_file = 'crop_recommendations.json'
    with open(output_file, 'w') as f:
        json.dump({
            'input_parameters': soil_params,
            'recommendations': recommendations
        }, f, indent=2)
    
    print(f"\\n{'=' * 60}")
    print(f"Results saved to: {output_file}")
    print(f"{'=' * 60}")


if __name__ == '__main__':
    main()
"""

with open('cropRecommendation.py', 'w', encoding='utf-8') as f:
    f.write(crop_recommendation_py)

print("✓ cropRecommendation.py created successfully")
