const API_URL = 'http://localhost:5000';

// Check login status
function checkLoginStatus() {
    const session = sessionStorage.getItem('userSession') || localStorage.getItem('userSession');
    
    if (session) {
        try {
            const userData = JSON.parse(session);
            const userInfo = document.getElementById('userInfo');
            const userName = document.getElementById('userName');
            
            if (userInfo && userName) {
                userName.textContent = userData.name || userData.username;
                userInfo.style.display = 'flex';
            }
            
            console.log('✅ User logged in:', userData.name);
        } catch (e) {
            console.error('Invalid session data');
        }
    }
}

// Handle logout
function handleLogout() {
    if (confirm('Are you sure you want to logout?')) {
        sessionStorage.removeItem('userSession');
        localStorage.removeItem('userSession');
        window.location.href = 'login.html';
    }
}

const canvas = document.getElementById('drawingCanvas');
const ctx = canvas.getContext('2d');
let isDrawing = false;
let lastX = 0;
let lastY = 0;

function initCanvas() {
    ctx.strokeStyle = '#000';
    ctx.lineWidth = 15;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.fillStyle = '#fff';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
}

function startDrawing(e) {
    isDrawing = true;
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    
    lastX = (e.clientX - rect.left) * scaleX || (e.touches[0].clientX - rect.left) * scaleX;
    lastY = (e.clientY - rect.top) * scaleY || (e.touches[0].clientY - rect.top) * scaleY;
}

function draw(e) {
    if (!isDrawing) return;
    e.preventDefault();
    
    const rect = canvas.getBoundingClientRect();
    const scaleX = canvas.width / rect.width;
    const scaleY = canvas.height / rect.height;
    
    const currentX = (e.clientX - rect.left) * scaleX || (e.touches[0].clientX - rect.left) * scaleX;
    const currentY = (e.clientY - rect.top) * scaleY || (e.touches[0].clientY - rect.top) * scaleY;
    
    ctx.beginPath();
    ctx.moveTo(lastX, lastY);
    ctx.lineTo(currentX, currentY);
    ctx.stroke();
    
    lastX = currentX;
    lastY = currentY;
}

function stopDrawing() {
    isDrawing = false;
}

canvas.addEventListener('mousedown', startDrawing);
canvas.addEventListener('mousemove', draw);
canvas.addEventListener('mouseup', stopDrawing);
canvas.addEventListener('mouseout', stopDrawing);
canvas.addEventListener('touchstart', startDrawing);
canvas.addEventListener('touchmove', draw);
canvas.addEventListener('touchend', stopDrawing);

document.getElementById('clearBtn').addEventListener('click', () => {
    initCanvas();
    document.getElementById('predictionMain').innerHTML = 
        '<div class="prediction-label">Draw something to start</div>';
    document.getElementById('top5List').innerHTML = '';
});

document.getElementById('predictBtn').addEventListener('click', async () => {
    const imageData = canvas.toDataURL('image/png');
    
    document.getElementById('predictionMain').innerHTML = 
        '<div class="prediction-label">Analyzing...</div>';
    
    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ image: imageData })
        });
        
        if (!response.ok) {
            throw new Error('Prediction failed');
        }
        
        const result = await response.json();
        displayResults(result);
        
    } catch (error) {
        console.error('Error:', error);
        document.getElementById('predictionMain').innerHTML = 
            '<div class="prediction-label">❌ Error: Make sure the backend is running</div>';
    }
});

function displayResults(result) {
    const { prediction, confidence, characteristics, top_5 } = result;
    
    // Build characteristics display
    let charInfo = '';
    if (characteristics) {
        if (characteristics.type === 'digit') {
            charInfo = `<div class="char-info">📊 Digit (Numeric value: ${characteristics.value})</div>`;
        } else if (characteristics.type === 'letter') {
            const caseText = characteristics.case === 'uppercase' ? 'Uppercase' : 'Lowercase';
            charInfo = `<div class="char-info">🔤 ${caseText} Letter (Position: ${characteristics.position}/26)</div>`;
        }
    }
    
    document.getElementById('predictionMain').innerHTML = `
        <div class="prediction-label">Predicted Character</div>
        <div class="prediction-character">${prediction}</div>
        <div class="prediction-confidence">${(confidence * 100).toFixed(2)}% confidence</div>
        ${charInfo}
    `;
    
    const top5HTML = top_5.map(item => {
        let itemInfo = '';
        if (item.characteristics) {
            if (item.characteristics.type === 'digit') {
                itemInfo = ' (Digit)';
            } else if (item.characteristics.type === 'letter') {
                itemInfo = ` (${item.characteristics.case === 'uppercase' ? 'Upper' : 'Lower'})`;
            }
        }
        
        return `
            <div class="prediction-item">
                <div class="prediction-char">${item.character}${itemInfo}</div>
                <div class="prediction-bar">
                    <div class="bar-container">
                        <div class="bar-fill" style="width: ${item.confidence * 100}%"></div>
                    </div>
                </div>
                <div class="prediction-percent">${(item.confidence * 100).toFixed(2)}%</div>
            </div>
        `;
    }).join('');
    
    document.getElementById('top5List').innerHTML = top5HTML;
}

async function checkAPIStatus() {
    try {
        const response = await fetch(`${API_URL}/api`);
        if (response.ok) {
            document.getElementById('apiStatus').innerHTML = '🟢 API Connected';
            document.getElementById('apiStatus').style.color = '#4caf50';
        }
    } catch (error) {
        document.getElementById('apiStatus').innerHTML = '🔴 API Disconnected';
        document.getElementById('apiStatus').style.color = '#f44336';
    }
}

initCanvas();
checkLoginStatus();
checkAPIStatus();
setInterval(checkAPIStatus, 5000);

document.addEventListener('keydown', (e) => {
    if (e.key === 'c' || e.key === 'C') {
        document.getElementById('clearBtn').click();
    } else if (e.key === 'Enter') {
        document.getElementById('predictBtn').click();
    }
});
