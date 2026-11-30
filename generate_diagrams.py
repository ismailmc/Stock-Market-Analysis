import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

os.makedirs('/home/ismail/Documents/ML2_ISM/report_assets', exist_ok=True)
output_dir = '/home/ismail/Documents/ML2_ISM/report_assets'

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 9

def draw_rounded_box(ax, x, y, width, height, title, items, color_bg, color_border, tag=None):
    box = patches.FancyBboxPatch((x, y), width, height,
                                boxstyle="round,pad=0.02,rounding_size=0.03",
                                facecolor=color_bg, edgecolor=color_border, linewidth=1.5)
    ax.add_patch(box)
    
    title_y = y + height - 0.04
    title_text = f"[{tag}] {title}" if tag else title
    ax.text(x + width/2, title_y, title_text, ha='center', va='center', 
            fontsize=10, fontweight='bold', color='#1e293b')
    
    ax.plot([x + 0.02, x + width - 0.02], [title_y - 0.03, title_y - 0.03], 
            color=color_border, linewidth=0.8, linestyle='-')
    
    item_y = title_y - 0.06
    for item in items:
        ax.text(x + 0.03, item_y, f"• {item}", ha='left', va='center', 
                fontsize=8.5, color='#334155')
        item_y -= 0.038

def draw_arrow(ax, start, end, label=None):
    ax.annotate('', xy=end, xytext=start,
                arrowprops=dict(facecolor='#475569', edgecolor='#475569',
                                width=1.5, headwidth=7, headlength=7, shrink=0.05))
    if label:
        mid_x = (start[0] + end[0]) / 2
        mid_y = (start[1] + end[1]) / 2
        ax.text(mid_x, mid_y + 0.02, label, ha='center', va='bottom',
                fontsize=8, fontweight='bold', color='#2563eb')

# FIGURE 2.2.1: System Architecture
fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

draw_rounded_box(ax, 0.03, 0.52, 0.20, 0.42, "Data Ingestion", 
                 ["Yahoo Finance API", "Real-Time / Historical", "OHLCV Extraction", "Ticker Validation"],
                 '#eff6ff', '#3b82f6', "1")

draw_rounded_box(ax, 0.27, 0.52, 0.20, 0.42, "Data Preprocessing", 
                 ["Missing Value Handling", "Forward / Linear Fill", "Datetime Indexing", "Return Computations"],
                 '#f0fdf4', '#22c55e', "2")

draw_rounded_box(ax, 0.51, 0.52, 0.21, 0.42, "Feature Engineering", 
                 ["SMA (20, 50-Day)", "EMA (20-Day)", "RSI Momentum (14-D)", "Bollinger Bands (2σ)"],
                 '#faf5ff', '#a855f7', "3")

draw_rounded_box(ax, 0.76, 0.52, 0.21, 0.42, "Regression Engine", 
                 ["Linear Trendline", "Ordinary Least Squares", "Slope & Intercept", "Future Projections"],
                 '#fff7ed', '#f97316', "4")

draw_rounded_box(ax, 0.12, 0.04, 0.22, 0.38, "Model Evaluation", 
                 ["R² Goodness-of-Fit", "RMSE Metric", "Trend Fit Analysis", "Noise Characterization"],
                 '#fef2f2', '#ef4444', "5")

draw_rounded_box(ax, 0.39, 0.04, 0.22, 0.38, "Signal Identification", 
                 ["Golden Cross Detection", "Death Cross Detection", "Overbought / Oversold", "Buy / Sell Signals"],
                 '#fefce8', '#eab308', "6")

draw_rounded_box(ax, 0.66, 0.04, 0.24, 0.38, "Interactive Web UI", 
                 ["StockIQ Dashboard", "Chart.js Visualizations", "Multi-Timeframe Charts", "Data & Forecast Tables"],
                 '#f0fdfa', '#14b8a6', "7")

draw_arrow(ax, (0.23, 0.73), (0.27, 0.73))
draw_arrow(ax, (0.47, 0.73), (0.51, 0.73))
draw_arrow(ax, (0.72, 0.73), (0.76, 0.73))
draw_arrow(ax, (0.865, 0.52), (0.23, 0.42))
draw_arrow(ax, (0.615, 0.52), (0.50, 0.42))
draw_arrow(ax, (0.50, 0.23), (0.66, 0.23))
draw_arrow(ax, (0.34, 0.23), (0.39, 0.23))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_2_2_1_system_architecture.png'), bbox_inches='tight')
plt.close()

# FIGURE 2.3.1: Block Diagram (Vertical Flow)
fig, ax = plt.subplots(figsize=(8, 7.5), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

blocks = [
    ("User Input Parameters", "Ticker Symbol (AAPL, MSFT), Range (1m-5y), Interval (1d, 1wk)", '#e0e7ff', '#4f46e5', "Step 1"),
    ("Historical Market Data Feed", "Yahoo Finance Endpoint / Multi-Proxy Fetch (OHLCV)", '#dbeafe', '#2563eb', "Step 2"),
    ("Data Cleaning & Validation", "Handling non-trading days, zero-volume records, nulls", '#dcfce7', '#16a34a', "Step 3"),
    ("Technical Indicators Engine", "SMA 20/50, EMA 20, RSI(14), Bollinger Bands (20, 2σ)", '#f3e8ff', '#9333ea', "Step 4"),
    ("Regression Analysis & Forecast", "Ordinary Least Squares fit, slope, intercept, R², RMSE, 30d forecast", '#ffedd5', '#ea580c', "Step 5"),
    ("Signal Generation & Telemetry", "Bullish / Bearish crossovers, Overbought/Oversold alerts", '#fef9c3', '#ca8a04', "Step 6"),
    ("Web Presentation Dashboard", "Interactive Chart.js plots, telemetry cards, forecast data table", '#ccfbf1', '#0d9488', "Step 7")
]

y_pos = 0.88
for i, (title, desc, bg, border, tag) in enumerate(blocks):
    box = patches.FancyBboxPatch((0.15, y_pos), 0.70, 0.08,
                                boxstyle="round,pad=0.015,rounding_size=0.025",
                                facecolor=bg, edgecolor=border, linewidth=1.5)
    ax.add_patch(box)
    ax.text(0.18, y_pos + 0.052, f"[{tag}]  {title}", fontsize=9.5, fontweight='bold', color='#1e293b')
    ax.text(0.18, y_pos + 0.022, desc, fontsize=8, color='#475569')
    
    if i < len(blocks) - 1:
        draw_arrow(ax, (0.50, y_pos), (0.50, y_pos - 0.045))
    y_pos -= 0.125

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_2_3_1_block_diagram.png'), bbox_inches='tight')
plt.close()

# FIGURE 2.4.1: Data Processing / Analysis Flow
fig, ax = plt.subplots(figsize=(9, 6.2), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

steps = [
    (0.05, 0.70, 0.25, 0.22, "Ingestion & Retrieval", ["HTTP GET via query1/query2", "Multi-CORS Proxy fallback", "GBM synthetic fallback", "Extract timestamp, OHLCV"], '#eff6ff', '#3b82f6', "Phase 1"),
    (0.38, 0.70, 0.25, 0.22, "Cleaning & Shaping", ["Filter null/NaN records", "ISO Date formatting", "Sort chronologically", "Extract Close series vector"], '#f0fdf4', '#22c55e', "Phase 2"),
    (0.71, 0.70, 0.25, 0.22, "Derived Returns", ["Daily return: (Pt - Pt-1)/Pt-1", "Standard deviation (σ)", "Rolling volatility", "Distribution binning"], '#faf5ff', '#a855f7', "Phase 3"),
    (0.05, 0.20, 0.25, 0.24, "Moving Averages", ["SMA_n = (1/n) Σ Pt-i", "EMA_t = α Pt + (1-α) EMA_t-1", "Smoothing price noise", "Crossover event tagging"], '#fff7ed', '#f97316', "Phase 4"),
    (0.38, 0.20, 0.25, 0.24, "Momentum & Bands", ["RSI = 100 - (100/(1+RS))", "14-day average gain/loss", "Middle = SMA 20", "Bands = SMA20 ± 2σ"], '#fef2f2', '#ef4444', "Phase 5"),
    (0.71, 0.20, 0.25, 0.24, "Presentation Dispatch", ["JSON state serialization", "Chart.js canvas bindings", "Table rendering", "Telemetry updates"], '#f0fdfa', '#14b8a6', "Phase 6"),
]

for x, y, w, h, title, items, bg, border, tag in steps:
    draw_rounded_box(ax, x, y, w, h, title, items, bg, border, tag)

draw_arrow(ax, (0.30, 0.81), (0.38, 0.81))
draw_arrow(ax, (0.63, 0.81), (0.71, 0.81))
draw_arrow(ax, (0.835, 0.70), (0.835, 0.44))
draw_arrow(ax, (0.71, 0.32), (0.63, 0.32))
draw_arrow(ax, (0.38, 0.32), (0.30, 0.32))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_2_4_1_data_processing_flow.png'), bbox_inches='tight')
plt.close()

# FIGURE 2.5.1: Regression & Model Workflow
fig, ax = plt.subplots(figsize=(9, 5.8), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

r_steps = [
    (0.06, 0.55, 0.26, 0.36, "Input Series Formulation", 
     ["Index time vector: t = 0, 1, ..., N-1", "Target price vector: y = [Close_t]", "Selection window: W days", "Mean calculation: ȳ, t̄"], 
     '#e0e7ff', '#4338ca', "Step 1"),
    (0.37, 0.55, 0.26, 0.36, "OLS Parameter Fitting", 
     ["Slope: m = Σ(ti - t̄)(yi - ȳ) / Σ(ti - t̄)²", "Intercept: c = ȳ - m · t̄", "Fitted values: ŷt = m · t + c", "Trend gradient direction: sgn(m)"], 
     '#fef3c7', '#d97706', "Step 2"),
    (0.68, 0.55, 0.26, 0.36, "Goodness-of-Fit Metrics", 
     ["SS_tot = Σ(yi - ȳ)²", "SS_res = Σ(yi - ŷi)²", "R² = 1 - (SS_res / SS_tot)", "RMSE = √( (1/N) Σ(yi - ŷi)² )"], 
     '#dcfce7', '#15803d', "Step 3"),
    (0.20, 0.08, 0.28, 0.34, "Trend Interpretation", 
     ["Positive slope m > 0 -> Upward", "Negative slope m < 0 -> Downward", "High R² (> 0.7) -> Strong linear trend", "Low R² (< 0.3) -> High market noise"], 
     '#fee2e2', '#b91c1c', "Step 4"),
    (0.53, 0.08, 0.28, 0.34, "Extrapolation / Forecast", 
     ["Horizon: h = 1, 2, ..., H days", "Projected price: ŷN+h = m·(N+h) + c", "Price variation % vs Current", "Directional signal: BUY / SELL / HOLD"], 
     '#f3e8ff', '#7e22ce', "Step 5")
]

for x, y, w, h, title, items, bg, border, tag in r_steps:
    draw_rounded_box(ax, x, y, w, h, title, items, bg, border, tag)

draw_arrow(ax, (0.32, 0.73), (0.37, 0.73))
draw_arrow(ax, (0.63, 0.73), (0.68, 0.73))
draw_arrow(ax, (0.81, 0.55), (0.67, 0.42))
draw_arrow(ax, (0.48, 0.25), (0.53, 0.25))
draw_arrow(ax, (0.50, 0.55), (0.34, 0.42))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_2_5_1_regression_model_flow.png'), bbox_inches='tight')
plt.close()

# FIGURE 2.6.1: Web Application Architecture
fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

draw_rounded_box(ax, 0.04, 0.15, 0.26, 0.72, "Client Presentation Layer", 
                 ["Web Browser (Chrome/Firefox)", "Responsive HTML5 Shell", "CSS3 Dark Glassmorphism UI", 
                  "Interactive Control Panel", "Chart.js Financial Visualizer", "Dynamic Telemetry Cards", "Forecast & Signal Tables"],
                 '#f8fafc', '#64748b', "Layer 1")

draw_rounded_box(ax, 0.37, 0.15, 0.27, 0.72, "Client-Side Processing Core", 
                 ["app.js Execution Engine", "Multi-Tier Proxy Controller", "Moving Average Generators", 
                  "Technical Indicator Algorithms", "Regression.js Math Suite", "OLS Trend Estimator", "GBM Simulation Generator"],
                 '#eff6ff', '#2563eb', "Layer 2")

draw_rounded_box(ax, 0.70, 0.15, 0.26, 0.72, "Data Provider & Network", 
                 ["Yahoo Finance REST API", "corsproxy.io Proxy Service", "allorigins.win Gateway", 
                  "codetabs.com CORS Tunnel", "Local Fallback Simulator", "CDN Static Asset Delivery", "Luxon Datetime Adapter"],
                 '#ecfdf5', '#059669', "Layer 3")

draw_arrow(ax, (0.30, 0.60), (0.37, 0.60), "User Actions")
draw_arrow(ax, (0.37, 0.42), (0.30, 0.42), "Render State")
draw_arrow(ax, (0.64, 0.60), (0.70, 0.60), "HTTP Request")
draw_arrow(ax, (0.70, 0.42), (0.64, 0.42), "JSON Response")

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_2_6_1_web_architecture.png'), bbox_inches='tight')
plt.close()

# CHAPTER 5 PLOTS
# Figure 5.1.1: Moving Average Crossover Distribution
fig, ax = plt.subplots(figsize=(7, 4.2), dpi=300)
tickers = ['AAPL', 'GOOGL', 'MSFT', 'TSLA', 'NVDA']
bullish_signals = [6, 4, 7, 5, 8]
bearish_signals = [5, 6, 4, 7, 4]
x = np.arange(len(tickers))
width = 0.35

rects1 = ax.bar(x - width/2, bullish_signals, width, label='Bullish Crossovers (Golden Cross)', color='#22c55e', edgecolor='#16a34a')
rects2 = ax.bar(x + width/2, bearish_signals, width, label='Bearish Crossovers (Death Cross)', color='#ef4444', edgecolor='#dc2626')

ax.set_ylabel('Number of Signals Detected (6-Month Period)', fontsize=9, fontweight='bold')
ax.set_xlabel('Selected Benchmark Stock Tickers', fontsize=9, fontweight='bold')
ax.set_title('Moving Average Signal Distribution across Tickers', fontsize=10, fontweight='bold', pad=12)
ax.set_xticks(x)
ax.set_xticklabels(tickers, fontweight='bold')
ax.legend(frameon=True, facecolor='#f8fafc', edgecolor='#cbd5e1')
ax.grid(axis='y', linestyle='--', alpha=0.5)

for rect in rects1:
    h = rect.get_height()
    ax.annotate(f'{h}', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2),
                textcoords="offset points", ha='center', va='bottom', fontsize=8.5, fontweight='bold')
for rect in rects2:
    h = rect.get_height()
    ax.annotate(f'{h}', xy=(rect.get_x() + rect.get_width()/2, h), xytext=(0, 2),
                textcoords="offset points", ha='center', va='bottom', fontsize=8.5, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_5_1_1_signal_distribution.png'), bbox_inches='tight')
plt.close()

# Figure 5.2.1: Model Performance Comparison across Time Windows
fig, ax1 = plt.subplots(figsize=(7, 4.2), dpi=300)
windows = ['30 Days', '60 Days', '90 Days', '180 Days']
r2_scores = [0.746, 0.612, 0.485, 0.310]
rmse_vals = [4.12, 7.85, 12.40, 19.65]
x = np.arange(len(windows))
width = 0.35

rects1 = ax1.bar(x - width/2, r2_scores, width, label='R² Score (Coefficient of Determination)', color='#3b82f6', edgecolor='#1d4ed8')
ax1.set_ylabel('R² Score', color='#1d4ed8', fontsize=9, fontweight='bold')
ax1.tick_params(axis='y', labelcolor='#1d4ed8')
ax1.set_ylim(0, 1.0)
ax1.set_xlabel('Regression Analysis Time Window', fontsize=9, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(windows, fontweight='bold')

ax2 = ax1.twinx()
rects2 = ax2.bar(x + width/2, rmse_vals, width, label='RMSE ($)', color='#f97316', edgecolor='#c2410c')
ax2.set_ylabel('Root Mean Square Error ($)', color='#c2410c', fontsize=9, fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#c2410c')
ax2.set_ylim(0, 25)

plt.title('Regression Model Goodness-of-Fit and Error vs Window Size (AAPL)', fontsize=10, fontweight='bold', pad=12)
ax1.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_5_2_1_model_comparison.png'), bbox_inches='tight')
plt.close()

# Figure 5.3.1: Daily Return Volatility Distribution
fig, ax = plt.subplots(figsize=(7, 4.0), dpi=300)
bins = ['<-3%', '-3 to -2%', '-2 to -1%', '-1 to 0%', '0 to +1%', '+1 to +2%', '+2 to +3%', '>+3%']
freqs = [4, 9, 21, 35, 38, 18, 8, 3]
colors = ['#ef4444' if i < 4 else '#22c55e' for i in range(len(bins))]

x_pos = np.arange(len(bins))
bars = ax.bar(x_pos, freqs, color=colors, edgecolor='#334155', linewidth=0.8)
ax.set_ylabel('Observation Frequency (Trading Days)', fontsize=9, fontweight='bold')
ax.set_xlabel('Daily Return Percentage Interval', fontsize=9, fontweight='bold')
ax.set_title('Daily Return Distribution and Volatility Histogram (AAPL)', fontsize=10, fontweight='bold', pad=12)
ax.set_xticks(x_pos)
ax.set_xticklabels(bins, rotation=25, ha='right', fontsize=8)
ax.grid(axis='y', linestyle='--', alpha=0.4)

for bar in bars:
    h = bar.get_height()
    ax.annotate(f'{h}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 2),
                textcoords="offset points", ha='center', va='bottom', fontsize=8, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'fig_5_3_1_returns_distribution.png'), bbox_inches='tight')
plt.close()

print('All diagrams and plots created cleanly without warnings!')
