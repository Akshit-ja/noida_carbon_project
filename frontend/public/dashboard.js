// Dashboard Functionality
// Use window globals for API and auth - Don't redeclare!
const API_BASE = window.API_BASE || 'http://localhost:5000';
const getAuthHeaders = window.getAuthHeaders || function() {
    const token = localStorage.getItem('sessionToken');
    return {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    };
};

let taskCounter = 0;

console.log('========================================');
console.log('🎯 DASHBOARD.JS LOADED - VERSION: FINAL_FIX_V2');
console.log('========================================');
console.log('[Dashboard] Dashboard.js loaded successfully');
console.log('[Dashboard] API_BASE:', API_BASE);

// Handle Task Scheduling
window.handleSchedule = async function handleSchedule(event) {
    console.log('[Schedule] ===== FUNCTION CALLED =====');
    console.log('[Schedule] Event:', event);
    console.log('[Schedule] Event type:', event?.type);
    
    if (event) {
        event.preventDefault();
        event.stopPropagation();
        event.stopImmediatePropagation();
    }
    
    console.log('[Schedule] Form submission prevented');
    
    try {
        const jobSize = parseInt(document.getElementById('schedJobSize').value);
        let location = document.getElementById('schedLocation').value;
        let modelType = document.getElementById('schedModelType').value;
        const flexibility = parseInt(document.getElementById('schedFlexibility').value);
        
        console.log('[Schedule] Form values:', { jobSize, location, modelType, flexibility });
        
        // Convert location format: "Noida/Delhi" -> "noida-delhi"
        if (location.includes('/')) {
            location = location.toLowerCase().replace('/', '-').replace(/\s+/g, '');
        }
        
        // Convert model type: "Standard (Full Accuracy)" -> "standard"
        modelType = modelType.toLowerCase().split(' ')[0];
        
        console.log('[Schedule] Converted values:', { location, modelType });
        
        const submitBtn = event ? event.target.querySelector('button[type="submit"]') : document.querySelector('#scheduleForm button[type="submit"]');
        if (!submitBtn) {
            console.error('[Schedule] Submit button not found!');
            return false;
        }
        
        const originalText = submitBtn.innerHTML;
        submitBtn.innerHTML = '<span class="loading"></span> Optimizing Schedule...';
        submitBtn.disabled = true;
        
        console.log('[Schedule] Sending request to:', `${API_BASE}/schedule`);
        
        const response = await fetch(`${API_BASE}/schedule`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify({
                job_size: jobSize,
                location: location,
                model_type: modelType,
                flexibility_hours: flexibility
            })
        });
        
        console.log('[Schedule] Response status:', response.status);
        const data = await response.json();
        console.log('[Schedule] Response data:', data);
        
        if (response.ok) {
            console.log('[Schedule] Displaying results...');
            displayScheduleResults(data);
            taskCounter++;
            document.getElementById('totalTasks').textContent = taskCounter;
            
            // Reload profile to update carbon savings
            await loadUserProfile();
            
            // Show motivational message if available
            if (data.motivation) {
                showMotivationPopup("Great Job! 🎯", data.motivation);
                setTimeout(closePopup, 3000);
            }
        } else {
            console.error('[Schedule] Request failed:', data);
            alert('Schedule optimization failed: ' + (data.message || 'Unknown error'));
        }
        
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    } catch (error) {
        console.error('[Schedule] Error:', error);
        alert('Failed to connect to server. Please make sure the backend is running.');
        
        const submitBtn = event ? event.target.querySelector('button[type="submit"]') : document.querySelector('#scheduleForm button[type="submit"]');
        if (submitBtn) {
            submitBtn.innerHTML = 'Find Optimal Schedule';
            submitBtn.disabled = false;
        }
    }
    
    return false;
}

// Display Schedule Results
function displayScheduleResults(data) {
    console.log('[Schedule] Displaying results:', data);
    const resultsDiv = document.getElementById('scheduleResults');
    
    // Extract schedule data from response
    const schedule = data.schedule || data;
    
    // Calculate environmental impact
    const carbonEmissions = schedule.optimal_emission || 0;
    const savings = schedule.savings || 0;
    const savingsPct = schedule.savings_percentage || 0;
    const treesEquivalent = Math.ceil(carbonEmissions / 21.77); // 1 tree absorbs ~21.77 kg CO2/year
    const carDaysOffRoad = (carbonEmissions / 4.6).toFixed(1); // Average car emits 4.6 kg CO2/day
    const energyUsed = carbonEmissions / 0.5; // Rough estimate: 0.5 kg CO2 per kWh
    
    // Get renewable fraction from hourly predictions if available
    let renewableFraction = 0;
    if (schedule.hourly_predictions && schedule.hourly_predictions.length > 0) {
        const optimalHourData = schedule.hourly_predictions.find(h => h.hour === schedule.optimal_hour);
        renewableFraction = optimalHourData ? optimalHourData.renewable_fraction : 0;
    }
    
    const html = `
        <div class="result-success">
            <div class="result-header">
                <span class="result-icon">✅</span>
                <h3>Optimal Schedule Found!</h3>
            </div>
            
            <div class="result-grid">
                <div class="result-item">
                    <div class="result-label">Best Time to Run</div>
                    <div class="result-value highlight">${schedule.optimal_hour}:00</div>
                </div>
                <div class="result-item">
                    <div class="result-label">Carbon Emissions</div>
                    <div class="result-value">${carbonEmissions.toFixed(2)} kg CO₂</div>
                </div>
                <div class="result-item">
                    <div class="result-label">You'll Save</div>
                    <div class="result-value text-success">${savings.toFixed(2)} kg CO₂ (${savingsPct.toFixed(1)}%)</div>
                </div>
                <div class="result-item">
                    <div class="result-label">Current vs Optimal</div>
                    <div class="result-value">${schedule.current_emission ? schedule.current_emission.toFixed(2) : 'N/A'} → ${carbonEmissions.toFixed(2)} kg</div>
                </div>
            </div>
            
            <div class="impact-stats">
                <h4>🌍 Environmental Impact</h4>
                <div class="impact-grid">
                    <div class="impact-item">
                        <div class="impact-icon">🌳</div>
                        <div class="impact-value">${treesEquivalent}</div>
                        <div class="impact-label">Trees to offset</div>
                    </div>
                    <div class="impact-item">
                        <div class="impact-icon">🚗</div>
                        <div class="impact-value">${carDaysOffRoad}</div>
                        <div class="impact-label">Days car off road</div>
                    </div>
                    <div class="impact-item">
                        <div class="impact-icon">⚡</div>
                        <div class="impact-value">${energyUsed.toFixed(1)} kWh</div>
                        <div class="impact-label">Energy consumed</div>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    resultsDiv.innerHTML = html;
}

// Handle ML Model Optimizer
window.handleOptimizer = async function handleOptimizer(event) {
    console.log('[Optimizer] Function called');
    event.preventDefault();
    event.stopPropagation();
    
    const datasetSize = parseFloat(document.getElementById('datasetSize').value);
    const dataType = document.getElementById('dataType').value;
    const useCase = document.getElementById('useCase').value;
    const accuracyReq = parseInt(document.getElementById('accuracyReq').value) / 100; // Convert to 0-1
    
    console.log('[Optimizer] Form values:', { datasetSize, dataType, useCase, accuracyReq });
    
    const submitBtn = event.target.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<span class="loading"></span> Analyzing Dataset...';
    submitBtn.disabled = true;
    
    try {
        console.log('[Optimizer] Sending request to:', `${API_BASE}/optimizer/recommend`);
        const response = await fetch(`${API_BASE}/optimizer/recommend`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify({
                dataset_size: datasetSize,
                data_type: dataType,
                use_case: useCase,
                accuracy_requirement: accuracyReq
            })
        });
        
        console.log('[Optimizer] Response status:', response.status);
        const data = await response.json();
        console.log('[Optimizer] Response data:', data);
        
        if (response.ok) {
            displayOptimizerResults(data);
            
            // Show motivational message
            const messages = [
                "🌱 You're finally on the journey to make the Earth green!",
                "🎯 Almost there! Every optimized model counts!",
                "✨ Smart choice! You're reducing carbon footprint with AI!",
                "🌿 Excellent! Green computing at its finest!"
            ];
            const randomMsg = messages[Math.floor(Math.random() * messages.length)];
            showMotivationPopup("AI Optimization Success! 🤖", randomMsg);
            setTimeout(closePopup, 3000);
        } else {
            console.error('[Optimizer] Error response:', data);
            alert('Model recommendation failed: ' + (data.message || 'Unknown error'));
        }
    } catch (error) {
        console.error('[Optimizer] Exception:', error);
        alert('Failed to connect to server. Error: ' + error.message);
    } finally {
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    }
}

// Display Optimizer Results
function displayOptimizerResults(data) {
    console.log('[Optimizer] Received data:', data);
    const resultsDiv = document.getElementById('optimizerResults');
    
    // Extract data from backend response structure
    const recommendation = data.recommendation || {};
    const bestModel = recommendation.best_model || {};
    const impact = data.impact || {};
    
    if (!bestModel.model_type) {
        resultsDiv.innerHTML = `
            <div class="result-error">
                <p>⚠️ No suitable model found for your requirements.</p>
            </div>
        `;
        return;
    }
    
    const html = `
        <div class="result-success">
            <div class="result-header">
                <span class="result-icon">🤖</span>
                <h3>Recommended Model: ${bestModel.model_type.toUpperCase()}</h3>
            </div>
            
            <div class="result-grid">
                <div class="result-item">
                    <div class="result-label">Energy Efficiency</div>
                    <div class="result-value highlight">${bestModel.energy_consumption ? bestModel.energy_consumption.toFixed(1) : 'N/A'} kWh</div>
                </div>
                <div class="result-item">
                    <div class="result-label">Accuracy Tradeoff</div>
                    <div class="result-value">${(bestModel.accuracy_tradeoff * 100).toFixed(0)}%</div>
                </div>
                <div class="result-item">
                    <div class="result-label">Annual CO₂ Savings</div>
                    <div class="result-value">${impact.annual_carbon_saved_kg ? impact.annual_carbon_saved_kg.toFixed(1) : '0.0'} kg</div>
                </div>
                <div class="result-item">
                    <div class="result-label">Trees Equivalent</div>
                    <div class="result-value">${impact.trees_equivalent ? Math.round(impact.trees_equivalent) : 0}</div>
                </div>
            </div>
            
            <div style="margin-top: 20px; padding: 20px; background: #fff; border-radius: 10px;">
                <h4 style="color: var(--dark-green); margin-bottom: 10px;">💡 Why ${bestModel.model_type.toUpperCase()}?</h4>
                <p style="color: var(--gray); line-height: 1.8;">${bestModel.description || 'Best choice for your dataset!'}</p>
                <p style="color: var(--dark-green); margin-top: 10px; font-weight: 600;">
                    ⚡ ${bestModel.carbon_savings_vs_standard ? bestModel.carbon_savings_vs_standard.toFixed(1) : '0'}% less carbon vs standard model
                </p>
            </div>
            
            ${bestModel.recommended_for && bestModel.recommended_for.length > 0 ? `
            <div style="margin-top: 20px; padding: 20px; background: var(--pale-green); border-radius: 10px;">
                <h4 style="color: var(--dark-green); margin-bottom: 10px;">🎯 Best For:</h4>
                <ul style="color: var(--dark-gray); line-height: 1.8; padding-left: 20px;">
                    ${bestModel.recommended_for.map(use => `<li>${use}</li>`).join('')}
                </ul>
            </div>
            ` : ''}
        </div>
    `;
    
    resultsDiv.innerHTML = html;
}

// Handle Model Comparison
window.handleCompare = async function handleCompare(event) {
    console.log('[Compare] Function called');
    event.preventDefault();
    event.stopPropagation();
    
    const jobSize = parseInt(document.getElementById('compareJobSize').value);
    let location = document.getElementById('compareLocation').value;
    const tasks = parseInt(document.getElementById('compareTasks').value);
    
    console.log('[Compare] Form values (before conversion):', { jobSize, location, tasks });
    
    // Convert location format: "Noida/Delhi" -> "noida-delhi"
    if (location.includes('/')) {
        location = location.toLowerCase().replace('/', '-').replace(/\s+/g, '');
    } else {
        location = location.toLowerCase().replace(/\s+/g, '-');
    }
    
    console.log('[Compare] Converted location:', location);
    
    const submitBtn = event.target.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<span class="loading"></span> Comparing Models...';
    submitBtn.disabled = true;
    
    try {
        console.log('[Compare] Sending request to:', `${API_BASE}/optimizer/compare`);
        const response = await fetch(`${API_BASE}/optimizer/compare`, {
            method: 'POST',
            headers: getAuthHeaders(),
            body: JSON.stringify({
                job_size: jobSize,
                location: location,
                num_tasks: tasks
            })
        });
        
        console.log('[Compare] Response status:', response.status);
        const data = await response.json();
        console.log('[Compare] Response data:', data);
        
        if (response.ok) {
            displayComparisonResults(data);
            
            // Reload profile to update carbon savings
            await loadUserProfile();
            
            // Show motivational message
            showMotivationPopup(
                "Comparison Complete! 📊",
                "🎯 Almost there! You're making data-driven green decisions!"
            );
            setTimeout(closePopup, 3000);
        } else {
            console.error('[Compare] Error response:', data);
            alert('Model comparison failed: ' + (data.message || 'Unknown error'));
        }
    } catch (error) {
        console.error('[Compare] Exception:', error);
        alert('Failed to connect to server. Error: ' + error.message);
    } finally {
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    }
}

// Display Comparison Results
function displayComparisonResults(data) {
    console.log('[Compare] Received data:', data);
    const resultsDiv = document.getElementById('compareResults');
    
    // Extract data from backend response structure
    const comparison = data.comparison || {};
    const comparisons = comparison.comparisons || [];
    const savings = comparison.savings || {};
    
    if (comparisons.length === 0) {
        resultsDiv.innerHTML = `
            <div class="result-error">
                <p>⚠️ No comparison data available.</p>
            </div>
        `;
        return;
    }
    
    const bestModel = comparisons[0];
    
    const modelsHtml = comparisons.map((modelData) => {
        const isBest = modelData.model_type === bestModel.model_type;
        const standardEmission = comparisons.find(m => m.model_type === 'standard')?.carbon_emissions || 0;
        const savingsPct = standardEmission > 0 ? 
            ((standardEmission - modelData.carbon_emissions) / standardEmission * 100) : 0;
        
        return `
            <div class="comparison-card ${isBest ? 'best' : ''}">
                <div class="model-info">
                    <h4>${modelData.model_type.toUpperCase()} ${isBest ? '⭐ BEST CHOICE' : ''}</h4>
                    <p>${modelData.description || getModelDescription(modelData.model_type)}</p>
                </div>
                <div class="model-stats">
                    <div class="emission-value">${modelData.carbon_emissions.toFixed(2)} kg CO₂</div>
                    ${savingsPct > 0 ? `
                        <span class="savings-badge">-${savingsPct.toFixed(1)}% emissions</span>
                    ` : ''}
                    <div style="margin-top: 8px; font-size: 0.85em; color: var(--gray);">
                        Accuracy: ${(modelData.accuracy_tradeoff * 100).toFixed(0)}%
                    </div>
                </div>
            </div>
        `;
    }).join('');
    
    const treesEquivalent = Math.round(savings.kg_co2e / 21);
    const carsOffRoad = Math.round(savings.kg_co2e / 12);
    
    const html = `
        <div class="result-success">
            <div class="result-header">
                <span class="result-icon">📊</span>
                <h3>Model Comparison Results</h3>
            </div>
            
            <div class="comparison-grid">
                ${modelsHtml}
            </div>
            
            <div class="impact-stats">
                <h4>🌍 By choosing ${bestModel.model_type.toUpperCase()}, you can save:</h4>
                <div class="result-grid" style="margin-top: 20px;">
                    <div class="result-item">
                        <div class="result-label">Carbon Saved</div>
                        <div class="result-value highlight">${savings.kg_co2e ? savings.kg_co2e.toFixed(2) : '0.00'} kg CO₂</div>
                    </div>
                    <div class="result-item">
                        <div class="result-label">Savings Percentage</div>
                        <div class="result-value">${savings.percentage ? savings.percentage.toFixed(1) : '0.0'}%</div>
                    </div>
                    <div class="result-item">
                        <div class="result-label">🌳 Trees Equivalent</div>
                        <div class="result-value">${treesEquivalent}</div>
                    </div>
                    <div class="result-item">
                        <div class="result-label">🚗 Car Days Off Road</div>
                        <div class="result-value">${carsOffRoad}</div>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    resultsDiv.innerHTML = html;
}

// Get Model Description
function getModelDescription(modelName) {
    const descriptions = {
        'quantized': 'Optimized for maximum efficiency with minimal accuracy loss',
        'efficient': 'Balanced approach with good efficiency and accuracy',
        'standard': 'Full precision model with highest accuracy'
    };
    return descriptions[modelName] || '';
}

// Functions are now globally accessible (defined as window.functionName above)
console.log('[Dashboard] Dashboard.js loaded successfully');
console.log('[Dashboard] API_BASE:', API_BASE);
console.log('[Dashboard] All functions registered to window');
console.log('[Dashboard] Available functions:', {
    handleSchedule: typeof window.handleSchedule,
    handleOptimizer: typeof window.handleOptimizer,
    handleCompare: typeof window.handleCompare
});
