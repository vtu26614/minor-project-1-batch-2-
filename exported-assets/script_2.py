
# Create user-info.html (User Information Collection Page)
user_info_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>User Information - Smart Farming</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <div class="container">
        <header>
            <h1>🌾 User Information</h1>
            <p>Please provide your details to get personalized recommendations</p>
        </header>
        
        <div class="form-container">
            <form id="userInfoForm">
                <div class="form-group">
                    <label for="fullName">Full Name *</label>
                    <input type="text" id="fullName" name="fullName" required 
                           placeholder="Enter your full name">
                </div>
                
                <div class="form-group">
                    <label for="age">Age *</label>
                    <input type="number" id="age" name="age" required min="18" max="100"
                           placeholder="Enter your age">
                </div>
                
                <div class="form-group">
                    <label for="email">Email Address *</label>
                    <input type="email" id="email" name="email" required
                           placeholder="your.email@example.com">
                </div>
                
                <div class="form-group">
                    <label for="phone">Phone Number *</label>
                    <input type="tel" id="phone" name="phone" required
                           placeholder="+91 XXXXXXXXXX">
                </div>
                
                <div class="form-group">
                    <label for="state">State *</label>
                    <input type="text" id="state" name="state" required
                           placeholder="Enter your state">
                </div>
                
                <div class="form-group">
                    <label for="district">District *</label>
                    <input type="text" id="district" name="district" required
                           placeholder="Enter your district">
                </div>
                
                <div class="form-group">
                    <label for="farmSize">Farm Size (in acres) *</label>
                    <input type="number" id="farmSize" name="farmSize" required min="0" step="0.1"
                           placeholder="Enter farm size">
                </div>
                
                <div class="form-group">
                    <label for="soilType">Soil Type</label>
                    <select id="soilType" name="soilType">
                        <option value="">Select soil type</option>
                        <option value="clay">Clay</option>
                        <option value="loamy">Loamy</option>
                        <option value="sandy">Sandy</option>
                        <option value="silty">Silty</option>
                        <option value="peaty">Peaty</option>
                        <option value="chalky">Chalky</option>
                    </select>
                </div>
                
                <div class="button-group">
                    <button type="submit" class="btn btn-primary">Continue to Soil Analysis</button>
                    <button type="button" onclick="window.location.href='index.html'" 
                            class="btn btn-secondary">Back to Home</button>
                </div>
            </form>
        </div>
    </div>
    
    <script src="user-info.js"></script>
</body>
</html>"""

with open('user-info.html', 'w', encoding='utf-8') as f:
    f.write(user_info_html)

print("✓ user-info.html created successfully")
