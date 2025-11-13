
# Let's create a simple crop recommendation system based on the PDF information
# The system will use ML model features: N, P, K, temperature, humidity, pH, rainfall

# Sample crop recommendation data structure based on the project information
crop_database = {
    'rice': {
        'N_range': (60, 100),
        'P_range': (35, 60),
        'K_range': (35, 45),
        'temperature_range': (20, 27),
        'humidity_range': (80, 85),
        'pH_range': (5.0, 7.0),
        'rainfall_range': (180, 300),
        'description': 'Rice is suitable for clay, silty clay, and clay loam soils with high water requirements.'
    },
    'wheat': {
        'N_range': (70, 90),
        'P_range': (40, 60),
        'K_range': (30, 50),
        'temperature_range': (15, 28),
        'humidity_range': (50, 70),
        'pH_range': (6.0, 7.5),
        'rainfall_range': (50, 100),
        'description': 'Wheat grows well in all soils except heavy soil and requires moderate water.'
    },
    'maize': {
        'N_range': (75, 100),
        'P_range': (45, 65),
        'K_range': (35, 55),
        'temperature_range': (18, 27),
        'humidity_range': (55, 75),
        'pH_range': (5.5, 7.0),
        'rainfall_range': (60, 110),
        'description': 'Maize is versatile and can grow in various soil types with moderate rainfall.'
    },
    'cotton': {
        'N_range': (100, 130),
        'P_range': (35, 55),
        'K_range': (40, 60),
        'temperature_range': (21, 30),
        'humidity_range': (60, 80),
        'pH_range': (6.0, 8.0),
        'rainfall_range': (50, 100),
        'description': 'Cotton requires warm temperatures and well-drained soil.'
    },
    'chickpea': {
        'N_range': (30, 60),
        'P_range': (55, 75),
        'K_range': (60, 80),
        'temperature_range': (20, 30),
        'humidity_range': (60, 80),
        'pH_range': (6.0, 7.5),
        'rainfall_range': (60, 100),
        'description': 'Chickpea is a pulse crop suitable for cool climates with moderate rainfall.'
    },
    'tomato': {
        'N_range': (80, 110),
        'P_range': (50, 70),
        'K_range': (50, 70),
        'temperature_range': (20, 30),
        'humidity_range': (60, 80),
        'pH_range': (6.0, 7.0),
        'rainfall_range': (60, 120),
        'description': 'Tomato requires nutrient-rich soil and consistent watering.'
    }
}

print("Crop Database Created Successfully!")
print(f"Total Crops in Database: {len(crop_database)}")
print("\nCrops Available:")
for crop in crop_database.keys():
    print(f"- {crop.capitalize()}")
