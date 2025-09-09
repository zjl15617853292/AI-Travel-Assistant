// API基础URL
const API_BASE = '/api/v1';

// DOM元素
const travelForm = document.getElementById('travel-form');
const resultsSection = document.getElementById('results-section');
const resultsContent = document.getElementById('results-content');
const loading = document.getElementById('loading');

// 旅行计划表单提交
travelForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        user_id: document.getElementById('user-id').value,
        query: document.getElementById('query').value,
        destination: document.getElementById('destination').value || null
    };
    
    if (!formData.user_id || !formData.query) {
        showMessage('请填写用户ID和旅行需求', 'error');
        return;
    }
    
    await createTravelPlan(formData);
});

// 创建旅行计划
async function createTravelPlan(data) {
    showLoading(true);
    showResults(true);
    
    try {
        const response = await fetch(`${API_BASE}/plan`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        displayTravelPlan(result);
        
    } catch (error) {
        console.error('Error:', error);
        showMessage(`生成旅行计划失败: ${error.message}`, 'error');
    } finally {
        showLoading(false);
    }
}

// 快速搜索
async function quickSearch(type) {
    const location = document.getElementById('quick-location').value;
    
    if (!location) {
        showMessage('请输入城市名称', 'error');
        return;
    }
    
    showLoading(true);
    showResults(true);
    
    try {
        const response = await fetch(`${API_BASE}/quick-search`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                query: `查询${location}的${getSearchTypeName(type)}`,
                location: location,
                search_type: type
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        displayQuickSearchResult(result, type);
        
    } catch (error) {
        console.error('Error:', error);
        showMessage(`搜索失败: ${error.message}`, 'error');
    } finally {
        showLoading(false);
    }
}

// 显示旅行计划结果
function displayTravelPlan(result) {
    let html = `
        <div class="result-item">
            <h4>🎯 AI旅行规划建议</h4>
            <div style="white-space: pre-wrap; line-height: 1.8;">${result.response}</div>
        </div>
    `;
    
    if (result.estimated_cost) {
        html += `
            <div class="result-item">
                <h4>💰 预算估算</h4>
                <p style="font-size: 1.2rem; color: #2d3748; font-weight: bold;">
                    约 ¥${result.estimated_cost.toLocaleString()} 元
                </p>
            </div>
        `;
    }
    
    if (result.suggestions && result.suggestions.length > 0) {
        html += `
            <div class="suggestions">
                <h4>✨ 推荐建议</h4>
                <ul>
                    ${result.suggestions.map(suggestion => `<li>${suggestion}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    if (result.function_calls > 0) {
        html += `
            <div class="result-item">
                <h4>🔧 实时数据查询</h4>
                <p>本次规划调用了 ${result.function_calls} 次实时数据查询，为您提供最新信息。</p>
            </div>
        `;
    }
    
    resultsContent.innerHTML = html;
}

// 显示快速搜索结果
function displayQuickSearchResult(result, type) {
    let html = `<div class="result-item">`;
    
    switch (type) {
        case 'weather':
            html += formatWeatherResult(result.data);
            break;
        case 'hotels':
            html += formatHotelsResult(result.data);
            break;
        case 'attractions':
            html += formatAttractionsResult(result.data);
            break;
        default:
            html += `
                <h4>🔍 搜索结果</h4>
                <div style="white-space: pre-wrap; line-height: 1.8;">${result.data.response}</div>
            `;
    }
    
    html += `</div>`;
    resultsContent.innerHTML = html;
}

// 格式化天气结果
function formatWeatherResult(data) {
    if (data.error) {
        return `<h4>☀️ 天气信息</h4><p style="color: #e53e3e;">${data.error}</p>`;
    }
    
    const weather = data.weather?.[0] || {};
    const main = data.main || {};
    
    return `
        <h4>☀️ ${data.name || '未知城市'} 天气信息</h4>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-top: 15px;">
            <div style="background: #ebf8ff; padding: 15px; border-radius: 8px;">
                <strong>🌡️ 温度</strong><br>
                ${main.temp || 'N/A'}°C (体感 ${main.feels_like || 'N/A'}°C)
            </div>
            <div style="background: #f0fff4; padding: 15px; border-radius: 8px;">
                <strong>🌤️ 天气</strong><br>
                ${weather.description || 'N/A'}
            </div>
            <div style="background: #fef5e7; padding: 15px; border-radius: 8px;">
                <strong>💧 湿度</strong><br>
                ${main.humidity || 'N/A'}%
            </div>
        </div>
    `;
}

// 格式化酒店结果
function formatHotelsResult(data) {
    if (data.error) {
        return `<h4>🏨 酒店信息</h4><p style="color: #e53e3e;">${data.error}</p>`;
    }
    
    if (!data.success || !data.hotels || data.hotels.length === 0) {
        return `<h4>🏨 酒店信息</h4><p>未找到酒店信息</p>`;
    }
    
    let html = `<h4>🏨 推荐酒店</h4>`;
    
    data.hotels.forEach(hotel => {
        html += `
            <div style="background: #f8fafc; margin: 10px 0; padding: 15px; border-radius: 8px; border-left: 4px solid #4299e1;">
                <h5 style="color: #2d3748; margin-bottom: 8px;">${hotel.name}</h5>
                <p><strong>⭐ 评分:</strong> ${hotel.rating}/5.0 (${hotel.review_score}/10)</p>
                <p><strong>💰 价格:</strong> ¥${hotel.price_per_night}/晚</p>
                <p><strong>📍 位置:</strong> ${hotel.distance_to_center}</p>
                <p><strong>🎯 设施:</strong> ${hotel.amenities.join(', ')}</p>
            </div>
        `;
    });
    
    return html;
}

// 格式化景点结果
function formatAttractionsResult(data) {
    if (data.error) {
        return `<h4>🎭 景点信息</h4><p style="color: #e53e3e;">${data.error}</p>`;
    }
    
    if (!data.success || !data.attractions || data.attractions.length === 0) {
        return `<h4>🎭 景点信息</h4><p>未找到景点信息</p>`;
    }
    
    let html = `<h4>🎭 推荐景点</h4>`;
    
    data.attractions.forEach(attraction => {
        html += `
            <div style="background: #f8fafc; margin: 10px 0; padding: 15px; border-radius: 8px; border-left: 4px solid #48bb78;">
                <h5 style="color: #2d3748; margin-bottom: 8px;">${attraction.name}</h5>
                <p><strong>🏷️ 类别:</strong> ${attraction.category}</p>
                <p><strong>⭐ 评分:</strong> ${attraction.rating}/5.0</p>
                <p><strong>🎫 门票:</strong> ¥${attraction.ticket_price}</p>
                <p><strong>⏰ 开放时间:</strong> ${attraction.opening_hours}</p>
                <p><strong>🕐 建议游览:</strong> ${attraction.estimated_visit_time}</p>
                <p><strong>📝 描述:</strong> ${attraction.description}</p>
                <p><strong>✨ 亮点:</strong> ${attraction.highlights.join(', ')}</p>
            </div>
        `;
    });
    
    return html;
}

// 工具函数
function getSearchTypeName(type) {
    const names = {
        'weather': '天气',
        'hotels': '酒店',
        'attractions': '景点'
    };
    return names[type] || '信息';
}

function showLoading(show) {
    loading.style.display = show ? 'block' : 'none';
}

function showResults(show) {
    resultsSection.style.display = show ? 'block' : 'none';
    if (!show) {
        resultsContent.innerHTML = '';
    }
}

function showMessage(message, type) {
    // 移除旧消息
    const oldMessage = document.querySelector('.message');
    if (oldMessage) {
        oldMessage.remove();
    }
    
    // 创建新消息
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    messageDiv.textContent = message;
    
    // 插入到表单后面
    travelForm.parentNode.insertBefore(messageDiv, travelForm.nextSibling);
    
    // 3秒后自动移除
    setTimeout(() => {
        if (messageDiv.parentNode) {
            messageDiv.parentNode.removeChild(messageDiv);
        }
    }, 3000);
}

// 页面加载完成后的初始化
document.addEventListener('DOMContentLoaded', function() {
    console.log('智能旅行规划助手已加载');
    
    // 检查API连接
    fetch('/health')
        .then(response => response.json())
        .then(data => {
            if (data.status === 'healthy') {
                console.log('✅ API连接正常');
            }
        })
        .catch(error => {
            console.warn('⚠️ API连接检查失败:', error);
            showMessage('API服务连接异常，部分功能可能无法使用', 'error');
        });
});
