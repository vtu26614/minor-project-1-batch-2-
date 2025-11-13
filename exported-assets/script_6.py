
# Create user-info.js (JavaScript for user information form)
user_info_js = """// User Information Form Handler
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('userInfoForm');
    
    // Load existing user data if available
    loadUserData();
    
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        // Collect form data
        const userData = {
            fullName: document.getElementById('fullName').value,
            age: document.getElementById('age').value,
            email: document.getElementById('email').value,
            phone: document.getElementById('phone').value,
            state: document.getElementById('state').value,
            district: document.getElementById('district').value,
            farmSize: document.getElementById('farmSize').value,
            soilType: document.getElementById('soilType').value,
            timestamp: new Date().toISOString()
        };
        
        // Validate form
        if (!validateForm(userData)) {
            return;
        }
        
        // Store user data in localStorage
        localStorage.setItem('smartFarmingUserData', JSON.stringify(userData));
        
        // Show success message
        showSuccessMessage('Information saved successfully! Redirecting...');
        
        // Redirect to image analysis page
        setTimeout(() => {
            window.location.href = 'image-analysis.html';
        }, 1500);
    });
});

function validateForm(userData) {
    // Validate name
    if (userData.fullName.length < 3) {
        showErrorMessage('Please enter a valid full name');
        return false;
    }
    
    // Validate age
    if (userData.age < 18 || userData.age > 100) {
        showErrorMessage('Age must be between 18 and 100');
        return false;
    }
    
    // Validate email
    const emailRegex = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
    if (!emailRegex.test(userData.email)) {
        showErrorMessage('Please enter a valid email address');
        return false;
    }
    
    // Validate phone
    if (userData.phone.length < 10) {
        showErrorMessage('Please enter a valid phone number');
        return false;
    }
    
    // Validate farm size
    if (userData.farmSize <= 0) {
        showErrorMessage('Farm size must be greater than 0');
        return false;
    }
    
    return true;
}

function loadUserData() {
    const savedData = localStorage.getItem('smartFarmingUserData');
    if (savedData) {
        const userData = JSON.parse(savedData);
        document.getElementById('fullName').value = userData.fullName || '';
        document.getElementById('age').value = userData.age || '';
        document.getElementById('email').value = userData.email || '';
        document.getElementById('phone').value = userData.phone || '';
        document.getElementById('state').value = userData.state || '';
        document.getElementById('district').value = userData.district || '';
        document.getElementById('farmSize').value = userData.farmSize || '';
        document.getElementById('soilType').value = userData.soilType || '';
    }
}

function showSuccessMessage(message) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'success-message';
    messageDiv.textContent = message;
    
    const form = document.getElementById('userInfoForm');
    form.insertBefore(messageDiv, form.firstChild);
    
    setTimeout(() => {
        messageDiv.remove();
    }, 3000);
}

function showErrorMessage(message) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'error-message';
    messageDiv.textContent = message;
    
    const form = document.getElementById('userInfoForm');
    form.insertBefore(messageDiv, form.firstChild);
    
    setTimeout(() => {
        messageDiv.remove();
    }, 3000);
}
"""

with open('user-info.js', 'w', encoding='utf-8') as f:
    f.write(user_info_js)

print("✓ user-info.js created successfully")
