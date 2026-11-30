/* ================================================================
   StockIQ — app.js
   Stock Market Analysis: Moving Averages + Regression Forecast
   ================================================================ */

'use strict';

// ── STATE ────────────────────────────────────────────────────────
let state = {
  symbol: 'AAPL',
  period: '6mo',
  interval: '1d',
  dates: [],
  closes: [],
  opens: [],
  highs: [],
  lows: [],
  volumes: [],
  sma20: [],
  sma50: [],
  ema20: [],
  rsi: [],
  bollingerUpper: [],
  bollingerMiddle: [],
  bollingerLower: [],
  regResult: null,
  forecastPrices: [],
  forecastDates: [],
  currentChartType: 'price',
};

let mainChartInst = null;
let returnsChartInst = null;
let bollingerChartInst = null;

// ── CLOCK ────────────────────────────────────────────────────────
function updateClock() {
  const el = document.getElementById('liveClock');
  if (!el) return;
  const now = new Date();
  el.textContent = now.toLocaleString('en-IN', {
    timeZone:'Asia/Kolkata', weekday:'short', year:'numeric',
    month:'short', day:'numeric', hour:'2-digit', minute:'2-digit', second:'2-digit'
  });
}
setInterval(updateClock, 1000);
updateClock();

// ── TICKER BAR ───────────────────────────────────────────────────
const TICKER_DATA = [
  {sym:'AAPL', price:182.50, chg:+1.23}, {sym:'TSLA',  price:215.40, chg:-3.10},
  {sym:'MSFT', price:384.80, chg:+2.55}, {sym:'GOOGL', price:177.20, chg:+0.88},
  {sym:'NVDA', price:856.00, chg:+12.4}, {sym:'META',  price:494.60, chg:+5.30},
  {sym:'AMZN', price:187.90, chg:-1.05}, {sym:'BTC',   price:62480,  chg:+340 },
  {sym:'ETH',  price:3245,   chg:-28  }, {sym:'RELIANCE',price:2942, chg:+18  },
  {sym:'TCS',  price:3948,   chg:-22  }, {sym:'INFY',  price:1718,   chg:+9   },
  {sym:'SPY',  price:458.30, chg:+1.80}, {sym:'QQQ',   price:384.20, chg:+2.10},
];
function buildTicker() {
  const track = document.getElementById('tickerTrack');
  if (!track) return;
  const items = [...TICKER_DATA, ...TICKER_DATA]; // duplicate for seamless loop
  track.innerHTML = items.map(d => {
    const up  = d.chg >= 0;
    const pct = (Math.abs(d.chg) / d.price * 100).toFixed(2);
    const fmtP = d.price >= 1000 ? d.price.toLocaleString() : d.price.toFixed(2);
    return `<span class="ticker-item">
      <span class="ticker-sym">${d.sym}</span>
      <span class="ticker-price">$${fmtP}</span>
      <span class="ticker-chg ${up?'up':'down'}">${up?'▲':'▼'} ${pct}%</span>
    </span>`;
  }).join('');
}
buildTicker();

// ── HELPERS ──────────────────────────────────────────────────────
function fmt(v, dec=2) { return v != null ? Number(v).toFixed(dec) : '—'; }
function fmtK(v) {
  if (v == null) return '—';
  if (v >= 1e9) return (v/1e9).toFixed(2)+'B';
  if (v >= 1e6) return (v/1e6).toFixed(2)+'M';
  if (v >= 1e3) return (v/1e3).toFixed(1)+'K';
  return String(v);
}
function fmtCurrency(v, dec=2) {
  if (v == null) return '—';
  if (Math.abs(v) >= 1000)
    return '$' + Number(v).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
  return '$' + fmt(v, dec);
}
function showEl(id)  { const e=document.getElementById(id); if(e) e.style.display=''; }
function hideEl(id)  { const e=document.getElementById(id); if(e) e.style.display='none'; }
function setLoader(show, msg) {
  const wrap = document.getElementById('loaderWrap');
  if (wrap) wrap.style.display = show ? '' : 'none';
  if (msg) { const m=document.getElementById('loaderMsg'); if(m) m.textContent=msg; }
}
function showError(title, msg) {
  document.getElementById('errorTitle').textContent = title;
  document.getElementById('errorMsg').textContent   = msg;
  showEl('errorWrap');
}

// ── ANIMATED NUMBER COUNTER ──────────────────────────────────────
function animateValue(el, to, prefix='$') {
  if (!el) return;
  const from = 0, duration = 800;
  const start = performance.now();
  const step = (now) => {
    const p = Math.min((now - start) / duration, 1);
    const ease = 1 - Math.pow(1 - p, 3);
    const cur = from + (to - from) * ease;
    el.textContent = prefix + (Math.abs(to) >= 1000
      ? cur.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})
      : cur.toFixed(2));
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

// ── QUICK LOAD ───────────────────────────────────────────────────
function quickLoad(sym) {
  document.getElementById('symbolInput').value = sym;
  runAnalysis();
}


// ── FETCH DATA ───────────────────────────────────────────────────
function yahooUrl(symbol, period, interval) {
  return `https://query1.finance.yahoo.com/v8/finance/chart/${symbol}?range=${period}&interval=${interval}&includePrePost=false&corsDomain=finance.yahoo.com`;
}

async function tryFetch(url, opts) {
  const res = await fetch(url, opts);
  if (!res.ok) throw new Error('HTTP ' + res.status);
  return res;
}

async function fetchYahoo(symbol, period, interval) {
  const targetUrl = yahooUrl(symbol, period, interval);

  // Strategy 1: direct (works if CORS extension is installed)
  const directUrls = [
    'https://query1.finance.yahoo.com/v8/finance/chart/' + symbol + '?range=' + period + '&interval=' + interval + '&includePrePost=false',
    'https://query2.finance.yahoo.com/v8/finance/chart/' + symbol + '?range=' + period + '&interval=' + interval + '&includePrePost=false',
  ];
  for (const url of directUrls) {
    try {
      const res = await tryFetch(url, { mode: 'cors', signal: AbortSignal.timeout(5000) });
      return await res.json();
    } catch(_) {}
  }

  // Strategy 2: public CORS proxies
  const corsProxies = [
    'https://corsproxy.io/?' + encodeURIComponent(targetUrl),
    'https://api.allorigins.win/raw?url=' + encodeURIComponent(targetUrl),
    'https://api.codetabs.com/v1/proxy?quest=' + encodeURIComponent(targetUrl),
    'https://thingproxy.freeboard.io/fetch/' + targetUrl,
  ];
  for (const url of corsProxies) {
    try {
      const res = await tryFetch(url, { signal: AbortSignal.timeout(10000) });
      const text = await res.text();
      if (!text || text.trim() === '') continue;
      const json = JSON.parse(text);
      if (json.contents) return JSON.parse(json.contents); // allorigins wraps response
      return json;
    } catch(_) {}
  }

  // Strategy 3: GBM simulated data fallback — always works offline
  console.warn('[StockIQ] All fetch strategies failed — using simulated data for', symbol);
  return simulateStockData(symbol, period, interval);
}

// ── SIMULATED DATA FALLBACK (Geometric Brownian Motion) ───────────
function simulateStockData(symbol, period, interval) {
  const seeds = {
    'AAPL':182,'TSLA':215,'MSFT':385,'GOOGL':177,'AMZN':188,
    'NVDA':860,'META':495,'BTC-USD':63000,'ETH-USD':3250,
    'RELIANCE.NS':2950,'TCS.NS':3950,'INFY.NS':1720,
  };
  const basePrice = seeds[symbol.toUpperCase()] || (100 + Math.random()*400);
  const periodDays = {'1mo':22,'3mo':66,'6mo':132,'1y':252,'2y':504,'5y':1260};
  const totalDays  = periodDays[period] || 132;
  const step       = interval === '1wk' ? 7 : 1;
  const n          = Math.ceil(totalDays / step);
  const mu = 0.0003, sigma = 0.018;

  const timestamps=[], closes=[], opens=[], highs=[], lows=[], volumes=[];
  let price = basePrice;
  let d = new Date(Date.now() - totalDays * 86400000);

  for (let i = 0; i < n; i++) {
    while (interval === '1d' && (d.getDay()===0 || d.getDay()===6)) {
      d = new Date(d.getTime() + 86400000);
    }
    timestamps.push(Math.floor(d.getTime() / 1000));
    const z = boxMullerRandom();
    const open  = price;
    price = price * Math.exp(mu + sigma * z);
    const close = price;
    const spread = price * (0.005 + Math.random() * 0.015);
    highs.push(Math.max(open, close) + spread * Math.random());
    lows.push(Math.min(open, close)  - spread * Math.random());
    opens.push(open);
    closes.push(close);
    volumes.push(Math.round((5e6 + Math.random() * 20e6) * (basePrice < 500 ? 1 : 0.3)));
    d = new Date(d.getTime() + step * 86400000);
  }

  return {
    chart: {
      result: [{
        timestamps,
        meta: { symbol, currency: 'USD', regularMarketPrice: closes[closes.length-1] },
        indicators: { quote: [{ close:closes, open:opens, high:highs, low:lows, volume:volumes }] },
        _simulated: true
      }],
      error: null
    }
  };
}

function boxMullerRandom() {
  let u=0, v=0;
  while (u===0) u=Math.random();
  while (v===0) v=Math.random();
  return Math.sqrt(-2*Math.log(u)) * Math.cos(2*Math.PI*v);
}

// ── MATH HELPERS ─────────────────────────────────────────────────
function sma(arr, period) {
  return arr.map((_, i) => {
    if (i < period - 1) return null;
    const slice = arr.slice(i - period + 1, i + 1);
    return slice.reduce((a, b) => a + b, 0) / period;
  });
}

function ema(arr, period) {
  const k = 2 / (period + 1);
  const result = Array(arr.length).fill(null);
  let prevEma = arr.slice(0, period).reduce((a,b)=>a+b,0)/period;
  result[period-1] = prevEma;
  for (let i = period; i < arr.length; i++) {
    prevEma = arr[i]*k + prevEma*(1-k);
    result[i] = prevEma;
  }
  return result;
}

function rsi(arr, period=14) {
  const result = Array(arr.length).fill(null);
  const gains=[], losses=[];
  for (let i=1; i<arr.length; i++) {
    const d = arr[i]-arr[i-1];
    gains.push(d>0?d:0);
    losses.push(d<0?-d:0);
  }
  if (gains.length < period) return result;
  let avgGain = gains.slice(0,period).reduce((a,b)=>a+b)/period;
  let avgLoss = losses.slice(0,period).reduce((a,b)=>a+b)/period;
  result[period] = avgLoss===0 ? 100 : 100 - 100/(1+avgGain/avgLoss);
  for (let i=period; i<gains.length; i++) {
    avgGain = (avgGain*(period-1)+gains[i])/period;
    avgLoss = (avgLoss*(period-1)+losses[i])/period;
    result[i+1] = avgLoss===0 ? 100 : 100 - 100/(1+avgGain/avgLoss);
  }
  return result;
}

function bollinger(arr, period=20, stdFactor=2) {
  const mid = sma(arr, period);
  const upper=[], lower=[];
  for (let i=0; i<arr.length; i++) {
    if (mid[i]==null) { upper.push(null); lower.push(null); continue; }
    const slice = arr.slice(i-period+1, i+1);
    const mean  = mid[i];
    const std   = Math.sqrt(slice.reduce((a,b)=>a+(b-mean)**2,0)/period);
    upper.push(mean + stdFactor*std);
    lower.push(mean - stdFactor*std);
  }
  return { upper, middle:mid, lower };
}

function linearRegression(closes) {
  const n = closes.length;
  const pts = closes.map((v,i)=>[i,v]);
  const result = regression.linear(pts);
  // R²
  const mean = closes.reduce((a,b)=>a+b)/n;
  const ssTot = closes.reduce((a,v)=>a+(v-mean)**2, 0);
  const ssRes = pts.reduce((a,[x,y])=>{
    const pred = result.equation[0]*x + result.equation[1];
    return a+(y-pred)**2;
  }, 0);
  const r2 = 1 - ssRes/ssTot;
  return { slope:result.equation[0], intercept:result.equation[1], r2, predict:(x)=>result.equation[0]*x+result.equation[1] };
}

function dailyReturns(closes) {
  const ret=[];
  for(let i=1;i<closes.length;i++) ret.push((closes[i]-closes[i-1])/closes[i-1]*100);
  return ret;
}

// ── CHART DESTROY HELPER ─────────────────────────────────────────
function destroyChart(inst) {
  if(inst) { try{inst.destroy();}catch(e){} }
  return null;
}

// ── CHART TYPE SWITCH ────────────────────────────────────────────
function setChartType(type) {
  state.currentChartType = type;
  document.querySelectorAll('.pill').forEach(p=>p.classList.remove('active'));
  document.getElementById('pill'+type.charAt(0).toUpperCase()+type.slice(1)).classList.add('active');
  renderMainChart();
}

// ── RENDER MAIN CHART ────────────────────────────────────────────
function renderMainChart() {
  mainChartInst = destroyChart(mainChartInst);
  const ctx = document.getElementById('mainChart');
  const labels = state.dates;

  let datasets = [];
  let title = '';
  let yConfig = {};

  const gridColor = 'rgba(255,255,255,.04)';
  const textColor = '#4a5268';
  const axisColor = '#2a3048';

  switch (state.currentChartType) {

    case 'price': {
      title = state.symbol + ' — Price & Moving Averages';
      datasets.push({
        label:'Close Price', data:state.closes,
        borderColor:'#00d4ff',
        backgroundColor: (ctx2) => {
          const chart = ctx2.chart;
          const {ctx: c, chartArea} = chart;
          if (!chartArea) return 'transparent';
          const grad = c.createLinearGradient(0, chartArea.top, 0, chartArea.bottom);
          grad.addColorStop(0, 'rgba(0,212,255,.25)');
          grad.addColorStop(1, 'rgba(0,212,255,.00)');
          return grad;
        },
        borderWidth:2.5, pointRadius:0, fill:true, tension:0.35, order:4
      });
      if (document.getElementById('chkSMA20').checked && state.sma20.length) {
        datasets.push({ label:'SMA 20', data:state.sma20, borderColor:'#ffaa00',
          borderWidth:1.8, pointRadius:0, fill:false, tension:0.3, spanGaps:true, order:3 });
      }
      if (document.getElementById('chkSMA50').checked && state.sma50.length) {
        datasets.push({ label:'SMA 50', data:state.sma50, borderColor:'#ff4d6a',
          borderWidth:1.8, pointRadius:0, fill:false, tension:0.3, spanGaps:true, order:2 });
      }
      if (document.getElementById('chkEMA20').checked && state.ema20.length) {
        datasets.push({ label:'EMA 20', data:state.ema20, borderColor:'#00e5a0',
          borderWidth:1.8, pointRadius:0, fill:false, tension:0.3, spanGaps:true, order:1 });
      }
      yConfig = { ticks:{ color:textColor, callback:(v)=>'$'+v.toFixed(2) }, grid:{color:gridColor} };
      break;
    }

    case 'regression': {
      title = state.symbol + ' — Linear Regression + Forecast';
      const reg = state.regResult;
      const regLine = state.closes.map((_,i) => reg.predict(i));
      const allLabels   = [...labels, ...state.forecastDates];
      const forecastPad = Array(state.closes.length).fill(null);
      const forecastFull = [...forecastPad, ...state.forecastPrices];
      const regFull = regLine.concat(
        state.forecastPrices.map((_,i) => reg.predict(state.closes.length+i))
      );
      datasets.push({
        label:'Close Price', data:[...state.closes,...Array(state.forecastPrices.length).fill(null)],
        borderColor:'#00d4ff', backgroundColor:'rgba(0,212,255,.06)',
        borderWidth:2, pointRadius:0, fill:true, tension:0.35
      });
      datasets.push({
        label:'Regression Line', data:regFull,
        borderColor:'#ffaa00', borderDash:[8,4],
        borderWidth:2, pointRadius:0, fill:false, tension:0,
      });
      datasets.push({
        label:'Forecast', data:forecastFull,
        borderColor:'#00e5a0', backgroundColor:'rgba(0,229,160,.1)',
        borderWidth:2.5, pointRadius:4, pointBackgroundColor:'#00e5a0',
        fill:true, tension:0.25
      });
      mainChartInst = new Chart(ctx, {
        type:'line',
        data:{ labels:allLabels, datasets },
        options:buildChartOptions(title, textColor, gridColor, { ticks:{ color:textColor, callback:(v)=>'$'+v.toFixed(2) }, grid:{color:gridColor} })
      });
      return;
    }

    case 'rsi': {
      title = state.symbol + ' — RSI (14-Day)';
      datasets.push({
        label:'RSI', data:state.rsi,
        borderColor:'#a855f7', backgroundColor:'rgba(168,85,247,.08)',
        borderWidth:2.5, pointRadius:0, fill:true, tension:0.3, spanGaps:true
      });
      datasets.push({
        label:'Overbought (70)', data:Array(labels.length).fill(70),
        borderColor:'rgba(255,77,106,.4)', borderDash:[6,4],
        borderWidth:1.5, pointRadius:0, fill:false
      });
      datasets.push({
        label:'Oversold (30)', data:Array(labels.length).fill(30),
        borderColor:'rgba(0,229,160,.4)', borderDash:[6,4],
        borderWidth:1.5, pointRadius:0, fill:false
      });
      yConfig = { min:0, max:100, ticks:{ color:textColor }, grid:{color:gridColor} };
      break;
    }

    case 'volume': {
      title = state.symbol + ' — Trading Volume';
      const volColors = state.closes.map((c,i) =>
        i===0 || c >= state.closes[i-1] ? 'rgba(0,229,160,.6)' : 'rgba(255,77,106,.6)'
      );
      datasets.push({
        label:'Volume', data:state.volumes,
        backgroundColor:volColors,
        borderColor:'transparent', borderWidth:0, type:'bar'
      });
      yConfig = { ticks:{ color:textColor, callback:(v)=>fmtK(v) }, grid:{color:gridColor} };
      mainChartInst = new Chart(ctx, {
        type:'bar',
        data:{ labels, datasets },
        options:buildChartOptions(title, textColor, gridColor, yConfig)
      });
      return;
    }
  }



  mainChartInst = new Chart(ctx, {
    type:'line',
    data:{ labels, datasets },
    options:buildChartOptions(title, textColor, gridColor, yConfig)
  });
}

function buildChartOptions(title, textColor, gridColor, yConfig={}) {
  return {
    responsive:true, maintainAspectRatio:false,
    animation:{ duration:700, easing:'easeOutQuart' },
    interaction:{ mode:'index', intersect:false },
    plugins:{
      legend:{
        labels:{
          color:'#7a8399', usePointStyle:true, pointStyleWidth:10,
          font:{ size:12, family:"'Inter', sans-serif" }, padding:18
        }
      },
      title:{ display:false },
      tooltip:{
        backgroundColor:'rgba(6,8,16,.95)',
        titleColor:'#e8edf8',
        bodyColor:'#7a8399',
        borderColor:'rgba(255,255,255,.1)',
        borderWidth:1,
        padding:14,
        cornerRadius:10,
        titleFont:{ family:"'Inter',sans-serif", weight:'700', size:13 },
        bodyFont:{ family:"'JetBrains Mono',monospace", size:12 },
        callbacks:{
          label:(ctx) => {
            const v = ctx.parsed.y;
            if (v == null) return null;
            const s = ctx.dataset.label || '';
            if (s.toLowerCase().includes('volume')) return '  ' + s + ': ' + fmtK(v);
            if (s === 'RSI') return '  ' + s + ': ' + v.toFixed(2);
            return '  ' + s + ': ' + fmtCurrency(v);
          }
        }
      }
    },
    scales:{
      x:{
        type:'time',
        time:{ unit:'day', tooltipFormat:'MMM dd, yyyy',
          displayFormats:{ day:'MMM dd', week:'MMM dd', month:'MMM yy' } },
        ticks:{ color:textColor, maxTicksLimit:10, font:{ size:11, family:"'JetBrains Mono',monospace" } },
        grid:{ color:gridColor },
        border:{ color:'rgba(255,255,255,.06)' }
      },
      y:{
        position:'right',
        ticks:{ font:{ size:11, family:"'JetBrains Mono',monospace" } },
        grid:{ color:gridColor },
        border:{ color:'rgba(255,255,255,.06)' },
        ...yConfig
      }
    }
  };
}


// ── BOLLINGER CHART ───────────────────────────────────────────────
function renderBollingerChart() {
  bollingerChartInst = destroyChart(bollingerChartInst);
  const ctx   = document.getElementById('bollingerChart');
  const labels = state.dates;
  const gridColor='rgba(48,54,61,0.6)', textColor='#8b949e';
  bollingerChartInst = new Chart(ctx, {
    type:'line',
    data:{ labels, datasets:[
      { label:'Upper Band',data:state.bollingerUpper,borderColor:'rgba(248,81,73,.7)',
        borderWidth:1.5,pointRadius:0,fill:'+1',backgroundColor:'rgba(248,81,73,.05)',tension:0.3,spanGaps:true },
      { label:'Middle (SMA 20)',data:state.bollingerMiddle,borderColor:'#f7c948',
        borderWidth:1.5,pointRadius:0,fill:false,tension:0.3,spanGaps:true },
      { label:'Lower Band',data:state.bollingerLower,borderColor:'rgba(63,185,80,.7)',
        borderWidth:1.5,pointRadius:0,fill:false,backgroundColor:'rgba(63,185,80,.05)',tension:0.3,spanGaps:true },
      { label:'Close',data:state.closes,borderColor:'#58a6ff',
        borderWidth:2,pointRadius:0,fill:false,tension:0.3 }
    ]},
    options:{
      responsive:true, maintainAspectRatio:false,
      interaction:{mode:'index',intersect:false},
      plugins:{
        legend:{labels:{color:textColor,usePointStyle:true,font:{size:12}}},
        tooltip:{backgroundColor:'#1c2128',titleColor:'#e6edf3',bodyColor:'#8b949e',
          borderColor:'#30363d',borderWidth:1,padding:12,
          callbacks:{label:(c)=>c.parsed.y!=null?`${c.dataset.label}: $${c.parsed.y.toFixed(2)}`:null}
        }
      },
      scales:{
        x:{type:'time',time:{unit:'day',tooltipFormat:'MMM dd yyyy',
          displayFormats:{day:'MMM dd',week:'MMM dd',month:'MMM yy'}},
          ticks:{color:textColor,maxTicksLimit:10},grid:{color:gridColor}},
        y:{position:'right',ticks:{color:textColor,callback:(v)=>'$'+v.toFixed(2)},grid:{color:gridColor}}
      }
    }
  });
}

// ── RETURNS DISTRIBUTION CHART ────────────────────────────────────
function renderReturnsChart() {
  returnsChartInst = destroyChart(returnsChartInst);
  const ctx = document.getElementById('returnsChart');
  const rets = dailyReturns(state.closes);
  // histogram: bin into ~20 buckets
  const min = Math.min(...rets), max=Math.max(...rets);
  const bins=20, step=(max-min)/bins;
  const buckets=Array(bins).fill(0);
  const edges=Array(bins+1).fill(0).map((_,i)=>min+i*step);
  rets.forEach(r=>{ const b=Math.min(Math.floor((r-min)/step),bins-1); buckets[b]++; });
  const labels=edges.slice(0,-1).map((e,i)=>((e+edges[i+1])/2).toFixed(2)+'%');
  const colors=buckets.map((_,i)=>{
    const mid=(edges[i]+edges[i+1])/2;
    return mid>=0?'rgba(63,185,80,.7)':'rgba(248,81,73,.7)';
  });
  const gridColor='rgba(48,54,61,0.6)', textColor='#8b949e';
  returnsChartInst = new Chart(ctx,{
    type:'bar',
    data:{labels,datasets:[{label:'Frequency',data:buckets,backgroundColor:colors,borderWidth:0}]},
    options:{
      responsive:true,maintainAspectRatio:false,
      plugins:{
        legend:{labels:{color:textColor}},
        tooltip:{backgroundColor:'#1c2128',titleColor:'#e6edf3',bodyColor:'#8b949e',borderColor:'#30363d',borderWidth:1,padding:12}
      },
      scales:{
        x:{ticks:{color:textColor,maxTicksLimit:8},grid:{color:gridColor}},
        y:{ticks:{color:textColor},grid:{color:gridColor},title:{display:true,text:'Count',color:textColor}}
      }
    }
  });
}

// ── INFO PANELS ───────────────────────────────────────────────────
function infoRow(key, val, cls='') {
  return `<div class="info-row"><span class="key">${key}</span><span class="val ${cls}">${val}</span></div>`;
}

function populateRegression() {
  const r = state.regResult;
  if(!r) return;
  const sign = r.slope>=0?'+':'-';
  document.getElementById('regressionTable').innerHTML =
    infoRow('Model','Linear Regression')+
    infoRow('Slope (per day)',`${sign}$${Math.abs(r.slope).toFixed(4)}`, r.slope>=0?'green':'red')+
    infoRow('Intercept','$'+fmt(r.intercept))+
    infoRow('R² Score', fmt(r.r2,4), r.r2>0.7?'green':r.r2>0.4?'blue':'red')+
    infoRow('Fit Quality', r.r2>0.8?'Strong ✅':r.r2>0.5?'Moderate 🟡':'Weak ❌',
      r.r2>0.8?'green':r.r2>0.5?'blue':'red')+
    infoRow('Trend Direction', r.slope>=0?'📈 Upward':'📉 Downward', r.slope>=0?'green':'red')+
    infoRow('Forecast Horizon',`${document.getElementById('forecastDays').value} days`);
}

function populateMA() {
  const c = state.closes;
  const last = c[c.length-1];
  const s20  = state.sma20.filter(v=>v!=null).slice(-1)[0];
  const s50  = state.sma50.filter(v=>v!=null).slice(-1)[0];
  const e20  = state.ema20.filter(v=>v!=null).slice(-1)[0];
  const ma20sig = s20!=null?(last>s20?'Bullish 📈':'Bearish 📉'):'—';
  const ma50sig = s50!=null?(last>s50?'Bullish 📈':'Bearish 📉'):'—';
  document.getElementById('maTable').innerHTML =
    infoRow('Current Price', fmtCurrency(last))+
    infoRow('SMA 20', s20!=null?fmtCurrency(s20):'—', s20!=null&&last>s20?'green':'red')+
    infoRow('SMA 50', s50!=null?fmtCurrency(s50):'—', s50!=null&&last>s50?'green':'red')+
    infoRow('EMA 20', e20!=null?fmtCurrency(e20):'—', e20!=null&&last>e20?'green':'red')+
    infoRow('Signal (vs SMA20)', ma20sig, last>s20?'green':'red')+
    infoRow('Signal (vs SMA50)', ma50sig, last>s50?'green':'red')+
    infoRow('Golden Cross',s20!=null&&s50!=null&&s20>s50?'Yes ✅ (Bullish)':'No ❌', s20>s50?'green':'red');
}

function populateStats() {
  const c = state.closes;
  const n = c.length;
  const mn = Math.min(...c), mx=Math.max(...c);
  const mean = c.reduce((a,b)=>a+b)/n;
  const std  = Math.sqrt(c.reduce((a,b)=>a+(b-mean)**2,0)/n);
  const rets = dailyReturns(c);
  const avgRet = rets.reduce((a,b)=>a+b,0)/rets.length;
  const cv = (std/mean*100).toFixed(2);
  document.getElementById('statsTable').innerHTML =
    infoRow('Data Points', n)+
    infoRow('Mean Price', fmtCurrency(mean))+
    infoRow('Std Deviation','$'+fmt(std))+
    infoRow('Coeff. of Variation', cv+'%')+
    infoRow('Period Low', fmtCurrency(mn),'red')+
    infoRow('Period High', fmtCurrency(mx),'green')+
    infoRow('Price Range', fmtCurrency(mx-mn))+
    infoRow('Avg Daily Return', avgRet.toFixed(4)+'%', avgRet>=0?'green':'red')+
    infoRow('Last RSI(14)', state.rsi.filter(v=>v!=null).slice(-1)[0]?.toFixed(1)||'—');
}

function populateForecast() {
  const tbody = document.getElementById('forecastBody');
  const last  = state.closes[state.closes.length-1];
  let html='';
  state.forecastPrices.forEach((p,i)=>{
    const date = state.forecastDates[i];
    const chg  = ((p-last)/last*100);
    const cls  = chg>=2?'signal-up':chg<=-2?'signal-down':'signal-neutral';
    const sig  = chg>=2?'📈 BUY':chg<=-2?'📉 SELL':'⚖️ HOLD';
    html += `<tr>
      <td>${i+1}</td>
      <td>${new Date(date).toLocaleDateString('en-IN',{month:'short',day:'numeric',year:'numeric'})}</td>
      <td>${fmtCurrency(p)}</td>
      <td class="${cls}">${chg>=0?'+':''}${chg.toFixed(2)}%</td>
      <td class="${cls}">${sig}</td>
    </tr>`;
  });
  tbody.innerHTML = html;
}

// ── STAT CARDS ────────────────────────────────────────────────────
function populateStatCards() {
  const c     = state.closes;
  const last  = c[c.length-1];
  const prev  = c[c.length-2] || last;
  const chg   = last - prev;
  const chgPct= (chg / prev * 100).toFixed(2);
  const mn    = Math.min(...c), mx = Math.max(...c);
  const avgVol= (state.volumes.reduce((a,b) => a+b, 0) / state.volumes.length) || 0;
  const fp    = state.forecastPrices[state.forecastPrices.length-1] || last;
  const fpChg = ((fp - last) / last * 100).toFixed(2);
  const r2    = state.regResult?.r2 || 0;

  // Animated counters
  animateValue(document.getElementById('statPrice'), last, '$');
  animateValue(document.getElementById('stat52H'), mx, '$');
  animateValue(document.getElementById('stat52L'), mn, '$');
  animateValue(document.getElementById('statForecast'), fp, '$');

  document.getElementById('statVol').textContent = fmtK(avgVol);
  document.getElementById('statChange').textContent =
    (chg >= 0 ? '+' : '') + '$' + chg.toFixed(2) + ' (' + chgPct + '%)';
  document.getElementById('statChange').className =
    'stat-sub ' + (chg >= 0 ? 'val-green' : 'val-red');
  document.getElementById('statForecastChange').textContent =
    (fpChg >= 0 ? '+' : '') + fpChg + '% in ' + document.getElementById('forecastDays').value + 'd';
  document.getElementById('statForecastChange').className =
    'stat-sub ' + (fpChg >= 0 ? 'val-green' : 'val-red');
  document.getElementById('statR2').textContent = fmt(r2, 4);
  document.getElementById('statR2').className =
    'stat-value ' + (r2 > 0.7 ? 'val-green' : r2 > 0.4 ? 'val-blue' : 'val-red');
}


// ── GENERATE FORECAST DATES ───────────────────────────────────────
function genForecastDates(lastDate, n) {
  const dates=[];
  let d = new Date(lastDate);
  while(dates.length < n) {
    d = new Date(d.getTime()+86400000);
    const dow = d.getDay();
    if(dow!==0 && dow!==6) dates.push(d.toISOString().split('T')[0]);
  }
  return dates;
}

// ── MAIN ANALYSIS ─────────────────────────────────────────────────
async function runAnalysis() {
  const symbol   = document.getElementById('symbolInput').value.trim().toUpperCase();
  const period   = document.getElementById('periodSelect').value;
  const interval = document.getElementById('intervalSelect').value;
  const fdays    = parseInt(document.getElementById('forecastDays').value) || 30;
  if (!symbol) { showError('Input Error', 'Please enter a stock symbol.'); return; }

  state.symbol   = symbol;
  state.period   = period;
  state.interval = interval;

  hideEl('errorWrap');
  hideEl('simBanner');
  hideEl('statsSection');
  hideEl('chartSection');
  hideEl('chart2Section');
  hideEl('infoSection');
  setLoader(true, 'Fetching data for ' + symbol + '...');

  try {
    const json = await fetchYahoo(symbol, period, interval);
    const chart = json?.chart?.result?.[0];
    if (!chart) throw new Error(json?.chart?.error?.description || 'No data returned.');

    const isSimulated = !!chart._simulated;

    const timestamps = chart.timestamps || chart.timestamp || [];
    const quote      = chart.indicators?.quote?.[0] || {};
    const closes     = quote.close  || [];
    const opens      = quote.open   || [];
    const highs      = quote.high   || [];
    const lows       = quote.low    || [];
    const volumes    = quote.volume || [];

    if (!timestamps.length || !closes.length) throw new Error('Empty data received.');

    // filter out any null candles
    const clean = timestamps.map((t, i) => ({
      d: new Date(t * 1000).toISOString().split('T')[0],
      c: closes[i], o: opens[i], h: highs[i], l: lows[i], v: volumes[i]
    })).filter(x => x.c != null && !isNaN(x.c));

    state.dates   = clean.map(x => x.d);
    state.closes  = clean.map(x => x.c);
    state.opens   = clean.map(x => x.o);
    state.highs   = clean.map(x => x.h);
    state.lows    = clean.map(x => x.l);
    state.volumes = clean.map(x => x.v || 0);

    setLoader(true, 'Computing moving averages...');

    state.sma20  = sma(state.closes, 20);
    state.sma50  = sma(state.closes, 50);
    state.ema20  = ema(state.closes, 20);
    state.rsi    = rsi(state.closes, 14);

    const bb = bollinger(state.closes, 20, 2);
    state.bollingerUpper  = bb.upper;
    state.bollingerMiddle = bb.middle;
    state.bollingerLower  = bb.lower;

    setLoader(true, 'Running linear regression...');

    state.regResult = linearRegression(state.closes);

    const n = state.closes.length;
    const fPrices = [];
    for (let i = 0; i < fdays; i++) fPrices.push(state.regResult.predict(n + i));
    state.forecastPrices = fPrices;
    state.forecastDates  = genForecastDates(state.dates[state.dates.length - 1], fdays);

    setLoader(false);

    // Show simulated-data notice if live fetch failed
    if (isSimulated) {
      document.getElementById('simBannerSym').textContent = symbol;
      showEl('simBanner');
    }

    document.getElementById('chartTitle').textContent = symbol + ' — Price & Moving Averages';
    state.currentChartType = 'price';
    document.querySelectorAll('.pill').forEach(p => p.classList.remove('active'));
    document.getElementById('pillPrice').classList.add('active');

    showEl('statsSection');
    showEl('chartSection');
    showEl('chart2Section');
    showEl('infoSection');

    populateStatCards();
    renderMainChart();
    renderBollingerChart();
    renderReturnsChart();
    populateRegression();
    populateMA();
    populateStats();
    populateForecast();

    document.getElementById('chartSection').scrollIntoView({ behavior: 'smooth' });

  } catch (err) {
    setLoader(false);
    showError('Analysis failed for "' + symbol + '"', err.message || 'Unknown error.');
    console.error(err);
  }
}

// ── AUTO-LOAD ON PAGE READY ───────────────────────────────────────
window.addEventListener('load', () => {
  runAnalysis();
});
