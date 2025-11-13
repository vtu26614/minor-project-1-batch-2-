
# Create database connection script (database.js)
database_js = """// Database Connection and Management for Smart Farming System
// This uses localStorage for client-side data persistence

class SmartFarmingDatabase {
    constructor() {
        this.dbName = 'smartFarmingDB';
        this.version = 1.0;
        this.initializeDatabase();
    }
    
    // Initialize database structure
    initializeDatabase() {
        if (!localStorage.getItem(this.dbName)) {
            const initialDB = {
                users: [],
                soilAnalyses: [],
                cropRecommendations: [],
                settings: {
                    version: this.version,
                    createdAt: new Date().toISOString()
                }
            };
            localStorage.setItem(this.dbName, JSON.stringify(initialDB));
            console.log('Database initialized successfully');
        }
    }
    
    // Get database
    getDatabase() {
        const db = localStorage.getItem(this.dbName);
        return db ? JSON.parse(db) : null;
    }
    
    // Save database
    saveDatabase(db) {
        localStorage.setItem(this.dbName, JSON.stringify(db));
    }
    
    // User operations
    addUser(userData) {
        const db = this.getDatabase();
        const user = {
            id: this.generateId(),
            ...userData,
            createdAt: new Date().toISOString()
        };
        db.users.push(user);
        this.saveDatabase(db);
        return user;
    }
    
    getUserById(userId) {
        const db = this.getDatabase();
        return db.users.find(u => u.id === userId);
    }
    
    updateUser(userId, userData) {
        const db = this.getDatabase();
        const index = db.users.findIndex(u => u.id === userId);
        if (index !== -1) {
            db.users[index] = {
                ...db.users[index],
                ...userData,
                updatedAt: new Date().toISOString()
            };
            this.saveDatabase(db);
            return db.users[index];
        }
        return null;
    }
    
    // Soil analysis operations
    addSoilAnalysis(analysisData) {
        const db = this.getDatabase();
        const analysis = {
            id: this.generateId(),
            ...analysisData,
            createdAt: new Date().toISOString()
        };
        db.soilAnalyses.push(analysis);
        this.saveDatabase(db);
        return analysis;
    }
    
    getSoilAnalysisByUserId(userId) {
        const db = this.getDatabase();
        return db.soilAnalyses.filter(a => a.userId === userId);
    }
    
    // Crop recommendation operations
    addCropRecommendation(recommendationData) {
        const db = this.getDatabase();
        const recommendation = {
            id: this.generateId(),
            ...recommendationData,
            createdAt: new Date().toISOString()
        };
        db.cropRecommendations.push(recommendation);
        this.saveDatabase(db);
        return recommendation;
    }
    
    getCropRecommendationsByUserId(userId) {
        const db = this.getDatabase();
        return db.cropRecommendations.filter(r => r.userId === userId);
    }
    
    // Get all data
    getAllUsers() {
        const db = this.getDatabase();
        return db.users;
    }
    
    getAllSoilAnalyses() {
        const db = this.getDatabase();
        return db.soilAnalyses;
    }
    
    getAllCropRecommendations() {
        const db = this.getDatabase();
        return db.cropRecommendations;
    }
    
    // Export database
    exportDatabase() {
        const db = this.getDatabase();
        const dataStr = JSON.stringify(db, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(dataBlob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `smart-farming-db-${new Date().toISOString()}.json`;
        link.click();
        URL.revokeObjectURL(url);
    }
    
    // Clear database
    clearDatabase() {
        if (confirm('Are you sure you want to clear all data? This action cannot be undone.')) {
            localStorage.removeItem(this.dbName);
            this.initializeDatabase();
            console.log('Database cleared and reinitialized');
            return true;
        }
        return false;
    }
    
    // Generate unique ID
    generateId() {
        return Date.now().toString(36) + Math.random().toString(36).substr(2);
    }
    
    // Get statistics
    getStatistics() {
        const db = this.getDatabase();
        return {
            totalUsers: db.users.length,
            totalAnalyses: db.soilAnalyses.length,
            totalRecommendations: db.cropRecommendations.length,
            databaseVersion: db.settings.version,
            createdAt: db.settings.createdAt
        };
    }
}

// Initialize global database instance
const smartFarmingDB = new SmartFarmingDatabase();

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = SmartFarmingDatabase;
}
"""

with open('database.js', 'w', encoding='utf-8') as f:
    f.write(database_js)

print("✓ database.js created successfully")
