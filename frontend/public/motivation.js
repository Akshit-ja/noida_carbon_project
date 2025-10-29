// Motivational Popup System
// With user's exact phrases and additional green-themed messages

// Show Motivational Popup
function showMotivationPopup(title, message) {
    const popup = document.getElementById('motivationPopup');
    const popupTitle = document.getElementById('popupTitle');
    const popupMessage = document.getElementById('popupMessage');
    
    popupTitle.textContent = title;
    popupMessage.textContent = message;
    
    popup.classList.remove('hidden');
    
    // Auto-close after 5 seconds
    setTimeout(() => {
        if (!popup.classList.contains('hidden')) {
            closePopup();
        }
    }, 5000);
}

// Close Popup
function closePopup() {
    const popup = document.getElementById('motivationPopup');
    popup.classList.add('hidden');
}

// Random Motivational Messages (including user's exact phrases)
const motivationalMessages = [
    {
        title: "Green Journey Begins! 🌱",
        message: "You're finally on the journey to make the Earth green!"
    },
    {
        title: "Keep Going! 🎯",
        message: "Almost there! Every optimized task makes a difference!"
    },
    {
        title: "Amazing Progress! 🌿",
        message: "You're reducing carbon emissions one decision at a time!"
    },
    {
        title: "Eco-Warrior! 💚",
        message: "Your sustainable choices are saving the planet!"
    },
    {
        title: "Carbon Hero! 🦸",
        message: "Together we're building a greener future for generations!"
    },
    {
        title: "Planet Thanks You! 🌍",
        message: "Every gram of CO₂ saved brings us closer to sustainability!"
    },
    {
        title: "Green Computing! ♻️",
        message: "You're proving that technology and sustainability go hand-in-hand!"
    },
    {
        title: "Inspiring Change! ✨",
        message: "Your organization is leading the way to a carbon-neutral future!"
    }
];

// Get Random Motivation
function getRandomMotivation() {
    const random = Math.floor(Math.random() * motivationalMessages.length);
    return motivationalMessages[random];
}

// Show Random Motivation
function showRandomMotivation() {
    const { title, message } = getRandomMotivation();
    showMotivationPopup(title, message);
}

// Celebration Animation (for milestones)
function celebrateMilestone(carbonSaved) {
    const milestones = [
        { threshold: 10, title: "First Milestone! 🎉", message: "You've saved 10 kg CO₂! That's amazing!" },
        { threshold: 50, title: "Half Century! 🌟", message: "50 kg CO₂ saved! You're making real impact!" },
        { threshold: 100, title: "Century Club! 💯", message: "100 kg CO₂ saved! Incredible achievement!" },
        { threshold: 500, title: "Super Saver! 🏆", message: "500 kg CO₂ saved! You're a sustainability champion!" },
        { threshold: 1000, title: "Legendary! 👑", message: "1000 kg CO₂ saved! You're changing the world!" }
    ];
    
    const milestone = milestones.find(m => 
        carbonSaved >= m.threshold && 
        (carbonSaved - m.threshold) < 1 // Just crossed the threshold
    );
    
    if (milestone) {
        showMotivationPopup(milestone.title, milestone.message);
    }
}

// Streak Tracker (consecutive days of sustainable actions)
let sustainableStreak = 0;

function updateStreak() {
    const lastActionDate = localStorage.getItem('lastActionDate');
    const today = new Date().toDateString();
    
    if (lastActionDate === today) {
        // Already counted today
        return;
    }
    
    if (lastActionDate) {
        const yesterday = new Date();
        yesterday.setDate(yesterday.getDate() - 1);
        
        if (lastActionDate === yesterday.toDateString()) {
            // Consecutive day
            sustainableStreak++;
        } else {
            // Streak broken
            sustainableStreak = 1;
        }
    } else {
        sustainableStreak = 1;
    }
    
    localStorage.setItem('lastActionDate', today);
    localStorage.setItem('sustainableStreak', sustainableStreak);
    
    // Show streak message
    if (sustainableStreak > 1) {
        showMotivationPopup(
            `${sustainableStreak} Day Streak! 🔥`,
            `You've been making sustainable choices for ${sustainableStreak} days in a row!`
        );
    }
}

// Time-based Greetings
function getTimeBasedGreeting() {
    const hour = new Date().getHours();
    const userName = currentUser ? currentUser.company_name : 'there';
    
    if (hour < 12) {
        return {
            title: "Good Morning! 🌅",
            message: `Good morning, ${userName}! Ready to make today greener?`
        };
    } else if (hour < 18) {
        return {
            title: "Good Afternoon! ☀️",
            message: `Good afternoon, ${userName}! Keep up the great sustainable work!`
        };
    } else {
        return {
            title: "Good Evening! 🌙",
            message: `Good evening, ${userName}! End your day with another green choice!`
        };
    }
}

// Environmental Facts (educational popups)
const environmentalFacts = [
    "💡 Did you know? Data centers consume about 1% of global electricity!",
    "🌳 A single tree absorbs approximately 21 kg of CO₂ per year.",
    "♻️ Optimizing ML models can reduce energy consumption by up to 50%!",
    "🌍 Renewable energy sources like solar are most abundant between 10 AM - 4 PM.",
    "⚡ Running AI workloads during off-peak hours can cut carbon emissions by 30%.",
    "🎯 Quantized models use 4x less energy than standard models with minimal accuracy loss.",
    "🌿 If all organizations optimized their AI workloads, we could save millions of tons of CO₂ annually!",
    "📊 India's carbon intensity varies by location - choose wisely for maximum impact!"
];

// Show Random Fact
function showEnvironmentalFact() {
    const fact = environmentalFacts[Math.floor(Math.random() * environmentalFacts.length)];
    showMotivationPopup("Green Fact! 🧠", fact);
}

// Auto-show facts periodically (every 5 minutes when dashboard is active)
let factInterval = null;

function startFactInterval() {
    // Clear existing interval
    if (factInterval) {
        clearInterval(factInterval);
    }
    
    // Show fact every 5 minutes
    factInterval = setInterval(() => {
        if (!document.getElementById('dashboard').classList.contains('hidden')) {
            showEnvironmentalFact();
        }
    }, 300000); // 5 minutes
}

// Stop fact interval
function stopFactInterval() {
    if (factInterval) {
        clearInterval(factInterval);
        factInterval = null;
    }
}

// Initialize motivation system when dashboard loads
function initializeMotivationSystem() {
    // Show time-based greeting
    const { title, message } = getTimeBasedGreeting();
    setTimeout(() => {
        showMotivationPopup(title, message);
    }, 1000);
    
    // Start periodic facts
    startFactInterval();
}

// Clean up on logout
function cleanupMotivationSystem() {
    stopFactInterval();
}

// Make functions globally accessible for inline event handlers
window.showMotivationPopup = showMotivationPopup;
window.closePopup = closePopup;
window.initializeMotivationSystem = initializeMotivationSystem;
window.cleanupMotivationSystem = cleanupMotivationSystem;

console.log('[Motivation] Motivation.js loaded and functions registered');
