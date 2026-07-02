/**
 * 天气预报 — 前端交互逻辑
 * 原生 JavaScript，无框架依赖
 */

// ===== 状态管理 =====
let state = {
    currentCity: '',
    isLoading: false,
    error: null,
    weatherData: null,
};

// ===== DOM 元素引用 =====
const $ = (id) => document.getElementById(id);
const els = {
    searchInput: $('searchInput'),
    searchBtn: $('searchBtn'),
    citySuggestions: $('citySuggestions'),
    initialState: $('initialState'),
    loadingState: $('loadingState'),
    errorState: $('errorState'),
    errorText: $('errorText'),
    weatherData: $('weatherData'),
    cityName: $('cityName'),
    cityAdm: $('cityAdm'),
    weatherIcon: $('weatherIcon'),
    temperature: $('temperature'),
    weatherText: $('weatherText'),
    feelsLike: $('feelsLike'),
    humidity: $('humidity'),
    windInfo: $('windInfo'),
    windDir: $('windDir'),
    visibility: $('visibility'),
    pressure: $('pressure'),
    updateTime: $('updateTime'),
    forecastList: $('forecastList'),
    hourlyList: $('hourlyList'),
};

// ===== API 调用 =====

async function searchCity(query) {
    const resp = await fetch(`/api/city/search?query=${encodeURIComponent(query)}`);
    if (!resp.ok) throw new Error('搜索城市失败');
    const data = await resp.json();
    return data.cities || [];
}

async function fetchWeather(cityName) {
    const resp = await fetch(`/api/weather/all?city=${encodeURIComponent(cityName)}`);
    if (!resp.ok) {
        if (resp.status === 404) throw new Error('未找到该城市，请检查城市名称');
        throw new Error('天气查询失败，请稍后重试');
    }
    return await resp.json();
}

// ===== 渲染函数 =====

function renderCurrentWeather(data) {
    const { location, current, daily, hourly } = data;

    if (!location) return;

    els.cityName.textContent = location.name;
    els.cityAdm.textContent = `${location.adm1} · ${location.adm2}`;

    if (current) {
        els.weatherIcon.src = `https://devapi.qweather.com/img/weather/${current.icon}.png`;
        els.weatherIcon.alt = current.text;
        els.temperature.textContent = current.temp;
        els.weatherText.textContent = current.text;
        els.feelsLike.textContent = `${current.feelsLike}°C`;
        els.humidity.textContent = `${current.humidity}%`;
        els.windInfo.textContent = `${current.windScale}级 (${getWindDesc(current.windScale)})`;
        els.windDir.textContent = current.windDir;
        els.visibility.textContent = `${current.vis}km`;
        els.pressure.textContent = `${current.pressure}hPa`;

        if (current.updateTime) {
            els.updateTime.textContent = `数据更新: ${formatTime(current.updateTime)}`;
        }
    }
}

function renderForecast(dailyList) {
    if (!dailyList || !dailyList.length) {
        els.forecastList.innerHTML = '<p style="color:#636e72;padding:16px;">暂无预报数据</p>';
        return;
    }

    els.forecastList.innerHTML = dailyList.map(day => `
        <div class="forecast-card">
            <div class="day-date">${formatDate(day.date)}</div>
            <img class="day-icon" src="https://devapi.qweather.com/img/weather/${day.iconDay}.png"
                 alt="${day.textDay}" loading="lazy">
            <div class="day-text">${day.textDay}</div>
            <div class="day-temps">
                <span class="temp-high">${day.tempMax}°</span>
                <span class="temp-low">${day.tempMin}°</span>
            </div>
        </div>
    `).join('');
}

function renderHourly(hourlyList) {
    if (!hourlyList || !hourlyList.length) {
        els.hourlyList.innerHTML = '<p style="color:#636e72;padding:16px;">暂无逐小时数据</p>';
        return;
    }

    els.hourlyList.innerHTML = hourlyList.map(h => {
        const time = h.date.length >= 16 ? h.date.substring(11, 16) : h.date;
        return `
            <div class="hourly-item">
                <div class="hl-time">${time}</div>
                <img class="hl-icon" src="https://devapi.qweather.com/img/weather/${h.icon}.png"
                     alt="${h.text}" loading="lazy">
                <div class="hl-temp">${h.temp}°</div>
                ${h.pop && h.pop !== '0' ? `<div class="hl-pop">${h.pop}%</div>` : ''}
            </div>
        `;
    }).join('');
}

function setLoading(isLoading) {
    state.isLoading = isLoading;
    els.initialState.style.display = 'none';
    els.errorState.style.display = 'none';
    els.weatherData.style.display = 'none';
    els.loadingState.style.display = isLoading ? 'block' : 'none';
}

function showError(message) {
    state.error = message;
    els.initialState.style.display = 'none';
    els.loadingState.style.display = 'none';
    els.weatherData.style.display = 'none';
    els.errorText.textContent = message;
    els.errorState.style.display = 'block';
}

function showWeatherData(data) {
    state.weatherData = data;
    els.initialState.style.display = 'none';
    els.loadingState.style.display = 'none';
    els.errorState.style.display = 'none';
    els.weatherData.style.display = 'block';
}

function showInitialState() {
    state.weatherData = null;
    state.error = null;
    els.loadingState.style.display = 'none';
    els.errorState.style.display = 'none';
    els.weatherData.style.display = 'none';
    els.initialState.style.display = 'block';
}

// ===== 主查询逻辑 =====

async function queryWeather(cityName) {
    if (!cityName || !cityName.trim()) return;

    setLoading(true);

    try {
        const data = await fetchWeather(cityName.trim());
        renderCurrentWeather(data);
        renderForecast(data.daily);
        renderHourly(data.hourly);
        showWeatherData(data);
    } catch (err) {
        showError(err.message || '查询失败，请稍后重试');
    }
}

// ===== 城市搜索联想 =====

let debounceTimer = null;

async function handleInputSuggest(query) {
    if (!query || query.length < 1) {
        els.citySuggestions.innerHTML = '';
        return;
    }

    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(async () => {
        try {
            const cities = await searchCity(query);
            els.citySuggestions.innerHTML = cities
                .map(c => `<option value="${c.name}">${c.name} · ${c.adm1}</option>`)
                .join('');
        } catch {
            // 静默失败，不影响用户输入
        }
    }, 300);
}

// ===== 事件绑定 =====

els.searchBtn.addEventListener('click', () => {
    const city = els.searchInput.value.trim();
    if (city) queryWeather(city);
});

els.searchInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') {
        e.preventDefault();
        const city = els.searchInput.value.trim();
        if (city) queryWeather(city);
    }
});

els.searchInput.addEventListener('input', (e) => {
    handleInputSuggest(e.target.value);
});

// ===== 工具函数 =====

function formatTime(isoStr) {
    if (!isoStr) return '';
    try {
        if (isoStr.includes('+')) isoStr = isoStr.split('+')[0];
        const d = new Date(isoStr);
        const h = String(d.getHours()).padStart(2, '0');
        const m = String(d.getMinutes()).padStart(2, '0');
        return `${d.getMonth() + 1}月${d.getDate()}日 ${h}:${m}`;
    } catch {
        return isoStr.substring(0, 16);
    }
}

function formatDate(dateStr) {
    if (!dateStr) return '';
    const parts = dateStr.split('-');
    if (parts.length === 3) {
        const today = new Date();
        const d = new Date(parseInt(parts[0]), parseInt(parts[1]) - 1, parseInt(parts[2]));
        const diff = Math.round((d - today) / (1000 * 60 * 60 * 24));
        if (diff === 0) return '今天';
        if (diff === 1) return '明天';
        if (diff === 2) return '后天';
        return `${parseInt(parts[1])}/${parseInt(parts[2])}`;
    }
    return dateStr;
}

function getWindDesc(scale) {
    const map = {
        '0': '无风', '1': '软风', '2': '轻风', '3': '微风',
        '4': '和风', '5': '清风', '6': '强风', '7': '疾风',
        '8': '大风', '9': '烈风', '10': '狂风', '11': '暴风',
        '12': '飓风',
    };
    return map[scale] || `${scale}级`;
}

// ===== 初始化 =====
document.addEventListener('DOMContentLoaded', () => {
    showInitialState();
    // 如果URL中有city参数，自动查询
    const params = new URLSearchParams(window.location.search);
    const cityParam = params.get('city');
    if (cityParam) {
        els.searchInput.value = cityParam;
        queryWeather(cityParam);
    }
});
