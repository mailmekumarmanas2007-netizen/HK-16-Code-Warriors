// Dashboard Logic

document.addEventListener("DOMContentLoaded", () => {
    fetchDashboardData();
    const quickSpoilageForm = document.getElementById('quickSpoilageForm');
    if (quickSpoilageForm) {
        quickSpoilageForm.addEventListener('submit', handleQuickSpoilageTest);
    }
});

async function fetchDashboardData() {
    const token = localStorage.getItem('agrointel_token');
    if (!token) return;

    try {
        const response = await fetch('/api/dashboard-data', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });

        if (response.status === 401) {
            handleLogout(); // Token expired or invalid
            return;
        }

        const data = await response.json();
        renderDashboard(data);

    } catch (err) {
        console.error("Failed to fetch dashboard data:", err);
    }
}

function renderDashboard(data) {
    // Topbar User Info - Check if id exists on the executing page
    const userNameNode = document.getElementById('userName');
    const userLocNode = document.getElementById('userLocation');
    if (userNameNode) userNameNode.innerText = data.user.name;
    if (userLocNode) userLocNode.innerText = `${(data.user.role || 'USER').toUpperCase()} | ${data.user.location || 'Unknown Location'}`;

    // Profile Pic rendering globally across all dashboard pages
    const picNode = document.getElementById('userProfilePic');
    const iconNode = document.getElementById('userProfileIcon');
    if (data.user.profile_pic && picNode) {
        picNode.src = data.user.profile_pic;
        picNode.style.display = 'block';
        if (iconNode) iconNode.style.display = 'none';
    }

    // 1. Table: Active Batches (if table exists)
    const tbody = document.getElementById('batchesTableBody');
    if (tbody) {
        tbody.innerHTML = '';
        data.active_batches.forEach(batch => {
            let riskClass = 'badge-low';
            let riskText = 'Low';
            if (batch.spoilage_risk_score > 0.6) {
                riskClass = 'badge-high';
                riskText = 'High';
            } else if (batch.spoilage_risk_score > 0.3) {
                riskClass = 'badge-medium';
                riskText = 'Medium';
            }

            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${batch.crop_name}</strong></td>
                <td>${batch.storage_temp}°C</td>
                <td>${batch.humidity}%</td>
                <td>${batch.days_in_storage} days</td>
                <td><span class="badge ${riskClass}">${riskText} ${(batch.spoilage_risk_score * 100).toFixed(0)}%</span></td>
            `;
            tbody.appendChild(tr);
        });
    }

    // 2. Recommendations
    const recContainer = document.getElementById('aiRecommendations');
    if (recContainer && window.location.pathname.endsWith('/dashboard')) {
        recContainer.innerHTML = '';
        Object.entries(data.recommendations).forEach(([key, value]) => {
            const div = document.createElement('div');
            div.className = 'recommendation-item';
            let icon = '<i class="fa-solid fa-bell"></i>';
            if (key === 'next_crop') icon = '<i class="fa-solid fa-leaf"></i>';
            if (key === 'sell') icon = '<i class="fa-solid fa-money-bill-wave" style="color:var(--error-color);"></i>';

            div.innerHTML = `<div style="display:flex; gap:0.5rem; align-items:start;">
                <div style="margin-top:2px;">${icon}</div>
                <div>${value}</div>
            </div>`;
            recContainer.appendChild(div);
        });
    }

    // 3. Render Charts safely
    if (document.getElementById('soilHealthChart')) renderSoilChart(data.soil_health);
    if (document.getElementById('priceForecastChart')) renderPriceChart(data.price_forecast);
    if (document.getElementById('riskGaugeChart')) renderRiskGauge(data.financial_risk_score);
}

// Chart.js Default Config adjustments
Chart.defaults.color = getComputedStyle(document.documentElement).getPropertyValue('--text-muted').trim() || '#555';
Chart.defaults.font.family = 'Inter';

function renderSoilChart(soil) {
    const ctx = document.getElementById('soilHealthChart').getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Nitrogen', 'Phosphorus', 'Potassium', 'Organic Matter'],
            datasets: [{
                label: 'Nutrient Levels',
                data: [soil.nitrogen, soil.phosphorus, soil.potassium, soil.organic_matter * 10], // scaled OM for visibility
                backgroundColor: [
                    'rgba(46, 125, 50, 0.7)',
                    'rgba(129, 199, 132, 0.7)',
                    'rgba(255, 179, 0, 0.7)',
                    'rgba(141, 110, 99, 0.7)'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: { beginAtZero: true }
            }
        }
    });
}

function renderPriceChart(forecast) {
    const ctx = document.getElementById('priceForecastChart').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: forecast.labels,
            datasets: [
                {
                    label: 'Tomato (USD/kg)',
                    data: forecast.tomato_prices,
                    borderColor: '#e53935',
                    backgroundColor: 'rgba(229, 57, 53, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Potato (USD/kg)',
                    data: forecast.potato_prices,
                    borderColor: '#ffca28',
                    backgroundColor: 'rgba(255, 202, 40, 0.1)',
                    tension: 0.4,
                    fill: true
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false,
            }
        }
    });
}

function renderRiskGauge(score) {
    const ctx = document.getElementById('riskGaugeChart').getContext('2d');
    const riskText = document.getElementById('riskScoreText');

    // Simple doughnut for gauge
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Risk', 'Safe'],
            datasets: [{
                data: [score, 100 - score],
                backgroundColor: [
                    score > 60 ? '#e53935' : (score > 30 ? '#ffb300' : '#43a047'),
                    'rgba(200, 200, 200, 0.2)'
                ],
                borderWidth: 0,
                circumference: 180,
                rotation: 270,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '80%',
            plugins: {
                legend: { display: false },
                tooltip: { enabled: false }
            }
        }
    });

    let label = 'Low Risk';
    if (score > 30) label = 'Moderate Risk';
    if (score > 60) label = 'High Risk';
    riskText.innerText = `${score}/100 - ${label}`;
}


// Quick Test ML Fetch
async function handleQuickSpoilageTest(e) {
    e.preventDefault();
    const token = localStorage.getItem('agrointel_token');
    const crop = document.getElementById('qs-crop').value;
    const temp = document.getElementById('qs-temp').value;
    const humidity = document.getElementById('qs-hum').value;
    const days = document.getElementById('qs-days').value;
    const resultDiv = document.getElementById('qs-result');

    resultDiv.innerText = "Calculating...";

    try {
        const response = await fetch('/api/predict-spoilage', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({
                crop: crop,
                storage_temp: parseFloat(temp),
                humidity: parseFloat(humidity),
                days_stored: parseFloat(days)
            })
        });

        const data = await response.json();
        if (response.ok) {
            resultDiv.innerHTML = `Result: ${data.risk_probability * 100}% (${data.risk_level} Risk)<br>Confidence: ${data.confidence_score * 100}%`;
            resultDiv.style.color = data.risk_probability > 0.6 ? 'var(--error-color)' : 'var(--primary-color)';
        } else {
            resultDiv.innerText = "Error: " + data.message;
        }
    } catch (err) {
        resultDiv.innerText = "Fetch error.";
    }
}

// Dark Mode Toggle
function toggleTheme() {
    const body = document.documentElement;
    if (body.getAttribute('data-theme') === 'dark') {
        body.removeAttribute('data-theme');
        localStorage.setItem('agrointel_theme', 'light');
    } else {
        body.setAttribute('data-theme', 'dark');
        localStorage.setItem('agrointel_theme', 'dark');
    }
}

// Check local storage for theme
if (localStorage.getItem('agrointel_theme') === 'dark') {
    document.documentElement.setAttribute('data-theme', 'dark');
}
