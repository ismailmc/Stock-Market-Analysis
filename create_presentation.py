import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

blank_slide_layout = prs.slide_layouts[6]
assets_dir = '/home/ismail/Documents/ML2_ISM/report_assets'
output_pptx = '/home/ismail/Documents/ML2_ISM/StockIQ_Project_Presentation.pptx'

# Palette Constants
NAVY = RGBColor(15, 23, 42)        # #0F172A
ROYAL_BLUE = RGBColor(30, 58, 138)  # #1E3A8A
PRIMARY_BLUE = RGBColor(37, 99, 235)# #2563EB
SKY_BLUE = RGBColor(14, 165, 233)   # #0EA5E9
LIGHT_BG = RGBColor(248, 250, 252)  # #F8FAFC
CARD_BG = RGBColor(241, 245, 249)   # #F1F5F9
WHITE = RGBColor(255, 255, 255)
TEXT_DARK = RGBColor(30, 41, 59)    # #1E293B
TEXT_MUTED = RGBColor(100, 116, 139)# #64748B
BORDER_COLOR = RGBColor(226, 232, 240)
EMERALD = RGBColor(16, 185, 129)
AMBER = RGBColor(245, 158, 11)

def add_header_footer(slide, title_text, slide_num):
    # Top accent bar
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = PRIMARY_BLUE
    top_bar.line.fill.background()

    # Title box
    tbox = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.8))
    tf = tbox.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title_text.upper()
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.name = 'Trebuchet MS'
    p.font.color.rgb = ROYAL_BLUE

    # Title bottom divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.22), Inches(2.2), Inches(0.04))
    line.fill.solid()
    line.fill.fore_color.rgb = SKY_BLUE
    line.line.fill.background()

    # Footer line
    fline = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(7.0), Inches(11.733), Inches(0.02))
    fline.fill.solid()
    fline.fill.fore_color.rgb = BORDER_COLOR
    fline.line.fill.background()

    # Footer text
    fbox = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(9.5), Inches(0.35))
    ftf = fbox.text_frame
    ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
    fp = ftf.paragraphs[0]
    fp.text = "Stock Market Analysis (StockIQ)  |  Dept. of CSE (Cyber Security)  |  Vimal Jyothi Engineering College"
    fp.font.size = Pt(10)
    fp.font.name = 'Calibri'
    fp.font.color.rgb = TEXT_MUTED

    # Page Number
    pbox = slide.shapes.add_textbox(Inches(11.5), Inches(7.05), Inches(1.0), Inches(0.35))
    ptf = pbox.text_frame
    ptf.margin_left = ptf.margin_top = ptf.margin_right = ptf.margin_bottom = 0
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.RIGHT
    pp.text = f"{slide_num}"
    pp.font.size = Pt(10)
    pp.font.bold = True
    pp.font.name = 'Calibri'
    pp.font.color.rgb = PRIMARY_BLUE

def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=BORDER_COLOR, accent_color=None):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
    else:
        card.line.fill.background()
    
    # Left accent strip if specified
    if accent_color:
        accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top + Inches(0.05), Inches(0.12), height - Inches(0.1))
        accent.fill.solid()
        accent.fill.fore_color.rgb = accent_color
        accent.line.fill.background()
        
    return card

# =========================================================================
# SLIDE 1: TITLE SLIDE
# =========================================================================
s1 = prs.slides.add_slide(blank_slide_layout)

# Background deep navy banner across top-left
bg_shape = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg_shape.fill.solid()
bg_shape.fill.fore_color.rgb = LIGHT_BG
bg_shape.line.fill.background()

# Top accent bar
top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.2))
top_bar.fill.solid()
top_bar.fill.fore_color.rgb = PRIMARY_BLUE
top_bar.line.fill.background()

# College Emblem
emblem_path = os.path.join(assets_dir, 'stock_img-000.png')
if os.path.exists(emblem_path):
    s1.shapes.add_picture(emblem_path, Inches(0.9), Inches(0.65), height=Inches(1.25))

# Header info text
inst_box = s1.shapes.add_textbox(Inches(2.35), Inches(0.65), Inches(10.0), Inches(1.25))
itf = inst_box.text_frame
itf.margin_left = itf.margin_top = itf.margin_right = itf.margin_bottom = 0
ip1 = itf.paragraphs[0]
ip1.text = "VIMAL JYOTHI ENGINEERING COLLEGE, CHEMPERI"
ip1.font.size = Pt(16)
ip1.font.bold = True
ip1.font.name = 'Trebuchet MS'
ip1.font.color.rgb = NAVY

ip2 = itf.add_paragraph()
ip2.text = "Department of Computer Science and Engineering (Cyber Security)"
ip2.font.size = Pt(13)
ip2.font.name = 'Calibri'
ip2.font.color.rgb = TEXT_MUTED

ip3 = itf.add_paragraph()
ip3.text = "Course: PCCST503 – Machine Learning (APJ Abdul Kalam Technological University)"
ip3.font.size = Pt(12)
ip3.font.italic = True
ip3.font.name = 'Calibri'
ip3.font.color.rgb = PRIMARY_BLUE

# Title Card
add_card(s1, Inches(0.9), Inches(2.2), Inches(11.533), Inches(2.1), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=PRIMARY_BLUE)

t_box = s1.shapes.add_textbox(Inches(1.3), Inches(2.4), Inches(10.8), Inches(1.7))
ttf = t_box.text_frame
ttf.margin_left = ttf.margin_top = ttf.margin_right = ttf.margin_bottom = 0
tp1 = ttf.paragraphs[0]
tp1.text = "Stock Market Analysis (StockIQ)"
tp1.font.size = Pt(34)
tp1.font.bold = True
tp1.font.name = 'Trebuchet MS'
tp1.font.color.rgb = ROYAL_BLUE

tp2 = ttf.add_paragraph()
tp2.text = "Time-Series Visualization, Technical Indicators & Explainable Linear Regression"
tp2.font.size = Pt(18)
tp2.font.name = 'Calibri'
tp2.font.color.rgb = SKY_BLUE

tp3 = ttf.add_paragraph()
tp3.text = "B.Tech Machine Learning Mini Project  |  September 2026"
tp3.font.size = Pt(13)
tp3.font.italic = True
tp3.font.name = 'Calibri'
tp3.font.color.rgb = TEXT_MUTED

# Left Card: Team Members
add_card(s1, Inches(0.9), Inches(4.5), Inches(6.8), Inches(2.4), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=EMERALD)
tm_box = s1.shapes.add_textbox(Inches(1.2), Inches(4.65), Inches(6.3), Inches(2.1))
tmtf = tm_box.text_frame
tmtf.margin_left = tmtf.margin_top = tmtf.margin_right = tmtf.margin_bottom = 0
tmp = tmtf.paragraphs[0]
tmp.text = "PROJECT TEAM MEMBERS:"
tmp.font.size = Pt(13)
tmp.font.bold = True
tmp.font.name = 'Trebuchet MS'
tmp.font.color.rgb = ROYAL_BLUE

members = [
    ("Muhammed Ismail MC", "VML24CC041"),
    ("Sreenand RK", "VML24CC056"),
    ("Ditto Ben Joseph", "VML24CC025"),
    ("Anurag K", "VML24CC013"),
    ("Winston Anton", "VML24CC061")
]
for name, roll in members:
    p = tmtf.add_paragraph()
    p.text = f"•  {name}  ({roll})"
    p.font.size = Pt(12)
    p.font.name = 'Calibri'
    p.font.color.rgb = TEXT_DARK

# Right Card: Project Guide
add_card(s1, Inches(7.9), Inches(4.5), Inches(4.533), Inches(2.4), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=AMBER)
g_box = s1.shapes.add_textbox(Inches(8.2), Inches(4.65), Inches(4.0), Inches(2.1))
gtf = g_box.text_frame
gtf.margin_left = gtf.margin_top = gtf.margin_right = gtf.margin_bottom = 0
gp = gtf.paragraphs[0]
gp.text = "PROJECT SUPERVISOR:"
gp.font.size = Pt(13)
gp.font.bold = True
gp.font.name = 'Trebuchet MS'
gp.font.color.rgb = ROYAL_BLUE

gp2 = gtf.add_paragraph()
gp2.text = "Ms. Anu Tressa George"
gp2.font.size = Pt(16)
gp2.font.bold = True
gp2.font.name = 'Calibri'
gp2.font.color.rgb = TEXT_DARK

gp3 = gtf.add_paragraph()
gp3.text = "Assistant Professor\nDepartment of CSE (Cyber Security)\nVimal Jyothi Engineering College"
gp3.font.size = Pt(12)
gp3.font.name = 'Calibri'
gp3.font.color.rgb = TEXT_MUTED

# =========================================================================
# SLIDE 2: INTRODUCTION
# =========================================================================
s2 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s2, "Introduction to StockIQ", 2)

intro_points = [
    ("Dynamic Market Nature", "Stock prices change continuously throughout the trading day and can be difficult for investors and beginners to interpret without tools.", PRIMARY_BLUE),
    ("Data Visualization", "StockIQ provides an interactive platform to fetch and visualize historical Open, High, Low, Close, and Volume (OHLCV) stock data clearly.", SKY_BLUE),
    ("Technical Indicators", "The system calculates standard smoothing indicators (SMA 20, SMA 50, EMA 20, RSI, Bollinger Bands) to filter daily market noise.", EMERALD),
    ("Explainable Trend Analysis", "A straightforward Linear Regression model is applied to identify the general upward or downward price trajectory.", AMBER),
    ("Interactive Web Dashboard", "All analytics, charts, and price forecasts are presented in real time through an easy-to-use, responsive web dashboard.", ROYAL_BLUE)
]

for i, (title, desc, color) in enumerate(intro_points):
    top = Inches(1.55 + i * 1.05)
    add_card(s2, Inches(0.8), top, Inches(11.733), Inches(0.92), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=color)
    tb = s2.shapes.add_textbox(Inches(1.15), top + Inches(0.12), Inches(11.2), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = f"{i+1}.  {title}"
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.name = 'Trebuchet MS'
    p1.font.color.rgb = color
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(12.5)
    p2.font.name = 'Calibri'
    p2.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 3: PROBLEM STATEMENT
# =========================================================================
s3 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s3, "Problem Statement", 3)

problems = [
    ("Complex Raw Market Data", "Raw financial time-series tables contain thousands of data points that are overwhelming and difficult for beginners and students to interpret.", Inches(0.8), Inches(1.6)),
    ("Scattered Indicator Tools", "Key technical metrics such as moving averages, RSI, and volatility bands are often scattered across different commercial platforms with high complexity.", Inches(6.8), Inches(1.6)),
    ("Difficulty in Spotting General Trends", "Daily price fluctuations and sudden market noise make it challenging to understand whether a stock is on an overall upward or downward trajectory.", Inches(0.8), Inches(4.2)),
    ("Need for an Integrated, Explainable Tool", "There is a strong need for a simple, unified, and explainable tool that combines data retrieval, indicator calculation, and basic regression trendlines.", Inches(6.8), Inches(4.2))
]

for title, desc, left, top in problems:
    add_card(s3, left, top, Inches(5.733), Inches(2.35), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=ROYAL_BLUE)
    tb = s3.shapes.add_textbox(left + Inches(0.3), top + Inches(0.25), Inches(5.1), Inches(1.8))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(17)
    p1.font.bold = True
    p1.font.name = 'Trebuchet MS'
    p1.font.color.rgb = ROYAL_BLUE
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(13)
    p2.font.name = 'Calibri'
    p2.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 4: PROJECT OBJECTIVES
# =========================================================================
s4 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s4, "Project Objectives", 4)

objs = [
    ("1", "Display Historical Stock Data", "Acquire and display historical market data (Open, High, Low, Close, Volume) for user-selected stocks over multiple timeframes."),
    ("2", "Calculate Technical Indicators", "Implement mathematical algorithms to calculate SMA 20, SMA 50, EMA 20, RSI, and Bollinger Bands accurately."),
    ("3", "Visualize Market Trends", "Plot dynamic, interactive charts that allow users to inspect price movements and indicator overlays seamlessly."),
    ("4", "Apply Linear Regression", "Fit a simple Ordinary Least Squares Linear Regression model to identify the underlying price slope and trajectory."),
    ("5", "Provide an Intuitive Dashboard", "Deliver all results, telemetry cards, and forward projections through an accessible, responsive web interface.")
]

for i, (num, title, desc) in enumerate(objs):
    top = Inches(1.55 + i * 1.05)
    add_card(s4, Inches(0.8), top, Inches(11.733), Inches(0.92), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=PRIMARY_BLUE)
    
    # Number badge
    nb = s4.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1.1), top + Inches(0.18), Inches(0.55), Inches(0.55))
    nb.fill.solid()
    nb.fill.fore_color.rgb = PRIMARY_BLUE
    nb.line.fill.background()
    nbtf = nb.text_frame
    nbtf.margin_left = nbtf.margin_top = nbtf.margin_right = nbtf.margin_bottom = 0
    np = nbtf.paragraphs[0]
    np.alignment = PP_ALIGN.CENTER
    np.text = num
    np.font.size = Pt(15)
    np.font.bold = True
    np.font.name = 'Trebuchet MS'
    np.font.color.rgb = WHITE
    
    # Text
    tb = s4.shapes.add_textbox(Inches(1.85), top + Inches(0.12), Inches(10.4), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.name = 'Trebuchet MS'
    p1.font.color.rgb = ROYAL_BLUE
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(12)
    p2.font.name = 'Calibri'
    p2.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 5: SYSTEM WORKFLOW
# =========================================================================
s5 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s5, "System Workflow", 5)

steps = [
    ("Step 1", "User Input", "User selects a stock symbol (e.g. AAPL) and time period.", PRIMARY_BLUE),
    ("Step 2", "Data Retrieval", "Historical OHLCV data is fetched via Yahoo Finance API.", SKY_BLUE),
    ("Step 3", "Indicator Calculation", "SMA 20, SMA 50, EMA 20, RSI & Bollinger Bands computed.", EMERALD),
    ("Step 4", "Linear Regression", "OLS trendline fitted; slope and R² score evaluated.", AMBER),
    ("Step 5", "Visual Output", "Interactive charts, telemetry, and forecasts rendered.", ROYAL_BLUE)
]

card_w = Inches(2.15)
gap = Inches(0.24)
start_x = Inches(0.8)

for i, (step_num, title, desc, color) in enumerate(steps):
    left = start_x + i * (card_w + gap)
    add_card(s5, left, Inches(1.8), card_w, Inches(4.5), bg_color=WHITE, border_color=BORDER_COLOR)
    
    # Top color banner
    cbar = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, Inches(1.8), card_w, Inches(0.75))
    cbar.fill.solid()
    cbar.fill.fore_color.rgb = color
    cbar.line.fill.background()
    ctf = cbar.text_frame
    cp = ctf.paragraphs[0]
    cp.alignment = PP_ALIGN.CENTER
    cp.text = step_num
    cp.font.size = Pt(14)
    cp.font.bold = True
    cp.font.name = 'Trebuchet MS'
    cp.font.color.rgb = WHITE
    
    tb = s5.shapes.add_textbox(left + Inches(0.15), Inches(2.75), card_w - Inches(0.3), Inches(3.3))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    p1.text = title
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.name = 'Trebuchet MS'
    p1.font.color.rgb = NAVY
    
    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.text = desc
    p2.font.size = Pt(12)
    p2.font.name = 'Calibri'
    p2.font.color.rgb = TEXT_DARK
    
    # Arrow between cards
    if i < 4:
        arrow = s5.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, left + card_w + Inches(0.04), Inches(3.9), Inches(0.16), Inches(0.3))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = PRIMARY_BLUE
        arrow.line.fill.background()

# =========================================================================
# SLIDE 6: TECHNICAL INDICATORS
# =========================================================================
s6 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s6, "Technical Indicators Explained", 6)

indicators = [
    ("SMA 20 & SMA 50", "Simple Moving Average", [
        "Calculates the average closing price over 20 and 50 days.",
        "Smooths out day-to-day noise to highlight general trend direction.",
        "When SMA 20 crosses above SMA 50, it suggests a bullish trend (Golden Cross)."
    ], PRIMARY_BLUE, Inches(0.8), Inches(1.6)),
    
    ("EMA 20", "Exponential Moving Average", [
        "Similar to SMA, but assigns greater weight to recent closing prices.",
        "Reacts faster to recent price fluctuations than simple moving averages.",
        "Useful for short-term trend tracking and momentum shifts."
    ], SKY_BLUE, Inches(6.8), Inches(1.6)),
    
    ("RSI (14-Day)", "Relative Strength Index", [
        "Momentum oscillator that measures the speed and change of price moves.",
        "Values range from 0 to 100 on a standardized scale.",
        "Values above 70 indicate Overbought conditions; below 30 indicate Oversold."
    ], AMBER, Inches(0.8), Inches(4.3)),
    
    ("Bollinger Bands (20d, 2σ)", "Volatility Envelopes", [
        "Consists of a 20-day middle SMA with upper and lower boundary bands.",
        "Bands expand during high volatility and contract during stable periods.",
        "Prices near the upper band indicate high relative valuation."
    ], EMERALD, Inches(6.8), Inches(4.3))
]

for title, subtitle, bullets, color, left, top in indicators:
    add_card(s6, left, top, Inches(5.733), Inches(2.5), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=color)
    tb = s6.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), Inches(5.2), Inches(2.1))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(17)
    p1.font.bold = True
    p1.font.name = 'Trebuchet MS'
    p1.font.color.rgb = color
    p_sub = tf.add_paragraph()
    p_sub.text = subtitle
    p_sub.font.size = Pt(11.5)
    p_sub.font.italic = True
    p_sub.font.name = 'Calibri'
    p_sub.font.color.rgb = TEXT_MUTED
    for b in bullets:
        bp = tf.add_paragraph()
        bp.text = f"•  {b}"
        bp.font.size = Pt(11.5)
        bp.font.name = 'Calibri'
        bp.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 7: MACHINE LEARNING MODEL
# =========================================================================
s7 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s7, "Machine Learning: Linear Regression", 7)

# Left Column: How it Works
add_card(s7, Inches(0.8), Inches(1.6), Inches(5.733), Inches(5.1), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=PRIMARY_BLUE)
tb_l = s7.shapes.add_textbox(Inches(1.1), Inches(1.85), Inches(5.1), Inches(4.6))
tfl = tb_l.text_frame
tfl.word_wrap = True
tfl.margin_left = tfl.margin_top = tfl.margin_right = tfl.margin_bottom = 0

lp1 = tfl.paragraphs[0]
lp1.text = "How Linear Regression is Used:"
lp1.font.size = Pt(18)
lp1.font.bold = True
lp1.font.name = 'Trebuchet MS'
lp1.font.color.rgb = ROYAL_BLUE

l_bullets = [
    "Finds the best-fitting straight line through historical stock closing prices.",
    "Mathematical Model:  Price = (Slope × Day) + Intercept",
    "Slope Direction: A positive slope indicates an overall upward trend; a negative slope indicates a downward trend.",
    "Trend Extrapolation: The fitted line can be extended forward to display a simple baseline projection (5 to 90 days).",
    "Explainable Model: Unlike complex neural networks, the decision logic and trend gradient are fully transparent."
]
for b in l_bullets:
    p = tfl.add_paragraph()
    p.text = f"•  {b}"
    p.font.size = Pt(13)
    p.font.name = 'Calibri'
    p.font.color.rgb = TEXT_DARK

# Right Column: Evaluation & Reality Check
add_card(s7, Inches(6.8), Inches(1.6), Inches(5.733), Inches(5.1), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=AMBER)
tb_r = s7.shapes.add_textbox(Inches(7.1), Inches(1.85), Inches(5.1), Inches(4.6))
tfr = tb_r.text_frame
tfr.word_wrap = True
tfr.margin_left = tfr.margin_top = tfr.margin_right = tfr.margin_bottom = 0

rp1 = tfr.paragraphs[0]
rp1.text = "Evaluation Metric & Clarification:"
rp1.font.size = Pt(18)
rp1.font.bold = True
rp1.font.name = 'Trebuchet MS'
rp1.font.color.rgb = ROYAL_BLUE

r_bullets = [
    "R² Score (Goodness of Fit): Indicates how closely historical prices follow the fitted trendline (0 to 1).",
    "High R² (> 0.7): Strong, steady linear trend over the selected window.",
    "Low R² (< 0.3): High market noise or sideways consolidation.",
    "Root Mean Square Error (RMSE): Measures average fitting error in dollars.",
    "Important Clarification: Linear Regression estimates trend direction—it does NOT guarantee exact future stock prices."
]
for b in r_bullets:
    p = tfr.add_paragraph()
    p.text = f"•  {b}"
    p.font.size = Pt(13)
    p.font.name = 'Calibri'
    p.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 8: TECHNOLOGIES USED
# =========================================================================
s8 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s8, "Technologies & Tools Used", 8)

techs = [
    ("HTML5", "Modern semantic webpage layout and interface structure.", PRIMARY_BLUE),
    ("CSS3", "Responsive dark-mode UI with glassmorphism cards.", SKY_BLUE),
    ("JavaScript (ES6+)", "Client-side numerical processing and data transformations.", AMBER),
    ("Chart.js 4.4", "Interactive canvas charts for stock prices, volume, and RSI.", EMERALD),
    ("Yahoo Finance API", "Real-world financial market data source for global equities.", ROYAL_BLUE),
    ("Linear Regression", "Statistical trend modeling and simple price trajectory estimation.", NAVY)
]

for i, (name, role, color) in enumerate(techs):
    row = i // 3
    col = i % 3
    left = Inches(0.8 + col * 4.0)
    top = Inches(1.8 + row * 2.5)
    
    add_card(s8, left, top, Inches(3.733), Inches(2.2), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=color)
    tb = s8.shapes.add_textbox(left + Inches(0.3), top + Inches(0.25), Inches(3.2), Inches(1.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p1 = tf.paragraphs[0]
    p1.text = name
    p1.font.size = Pt(20)
    p1.font.bold = True
    p1.font.name = 'Trebuchet MS'
    p1.font.color.rgb = color
    
    p2 = tf.add_paragraph()
    p2.text = role
    p2.font.size = Pt(13)
    p2.font.name = 'Calibri'
    p2.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 9: APPLICATION SCREENSHOTS
# =========================================================================
s9 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s9, "StockIQ Application Interface", 9)

# Screenshot 1: Main Dashboard (AAPL)
img1_path = os.path.join(assets_dir, 'fig_4_1_aapl_dashboard.png')
if os.path.exists(img1_path):
    add_card(s9, Inches(0.8), Inches(1.55), Inches(5.733), Inches(4.9), bg_color=WHITE, border_color=BORDER_COLOR)
    s9.shapes.add_picture(img1_path, Inches(0.95), Inches(1.7), width=Inches(5.433))
    lbl1 = s9.shapes.add_textbox(Inches(0.95), Inches(5.8), Inches(5.433), Inches(0.5))
    ltf1 = lbl1.text_frame
    ltf1.margin_left = ltf1.margin_top = ltf1.margin_right = ltf1.margin_bottom = 0
    lp1 = ltf1.paragraphs[0]
    lp1.alignment = PP_ALIGN.CENTER
    lp1.text = "StockIQ Main Dashboard — Apple Inc. (AAPL)"
    lp1.font.size = Pt(12)
    lp1.font.bold = True
    lp1.font.name = 'Trebuchet MS'
    lp1.font.color.rgb = ROYAL_BLUE

# Screenshot 2: Telemetry & Indicators (Complete Full Analysis View)
img2_path = os.path.join(assets_dir, 'p14_ui_full.png')
if not os.path.exists(img2_path):
    img2_path = os.path.join(assets_dir, 'fig_4_2_googl_dashboard.png')
if os.path.exists(img2_path):
    add_card(s9, Inches(6.8), Inches(1.55), Inches(5.733), Inches(4.9), bg_color=WHITE, border_color=BORDER_COLOR)
    s9.shapes.add_picture(img2_path, Inches(6.95), Inches(1.7), width=Inches(5.433))
    lbl2 = s9.shapes.add_textbox(Inches(6.95), Inches(5.8), Inches(5.433), Inches(0.5))
    ltf2 = lbl2.text_frame
    ltf2.margin_left = ltf2.margin_top = ltf2.margin_right = ltf2.margin_bottom = 0
    lp2 = ltf2.paragraphs[0]
    lp2.alignment = PP_ALIGN.CENTER
    lp2.text = "Indicators, Regression Analytics & Price Forecast View"
    lp2.font.size = Pt(12)
    lp2.font.bold = True
    lp2.font.name = 'Trebuchet MS'
    lp2.font.color.rgb = ROYAL_BLUE

# =========================================================================
# SLIDE 10: RESULTS
# =========================================================================
s10 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s10, "Project Results", 10)

res_items = [
    ("Real-Time Data Display", "StockIQ successfully displays historical stock prices across multiple lookback windows (1 month to 5 years).", PRIMARY_BLUE),
    ("Indicator Synchronization", "Technical indicators (SMA 20, SMA 50, EMA 20, RSI, Bollinger Bands) are calculated and overlaid synchronously.", SKY_BLUE),
    ("Trend Identification via Regression", "Linear Regression effectively captures the general trend slope (+0.598 $/day for AAPL, indicating an upward trend).", EMERALD),
    ("Statistical Fit Evaluation", "The R² score reliably communicates model fit quality (e.g. 0.7459 for strong trend vs 0.0075 during sideways consolidation).", AMBER),
    ("Interactive User Exploration", "Users can visually inspect market patterns, compare indicators, and review day-by-day projected price tables.", ROYAL_BLUE)
]

for i, (title, desc, color) in enumerate(res_items):
    top = Inches(1.55 + i * 1.05)
    add_card(s10, Inches(0.8), top, Inches(11.733), Inches(0.92), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=color)
    tb = s10.shapes.add_textbox(Inches(1.15), top + Inches(0.12), Inches(11.2), Inches(0.7))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(15)
    p1.font.bold = True
    p1.font.name = 'Trebuchet MS'
    p1.font.color.rgb = color
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(12.5)
    p2.font.name = 'Calibri'
    p2.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 11: LIMITATIONS & FUTURE SCOPE
# =========================================================================
s11 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s11, "Limitations & Future Scope", 11)

# Left Column: Limitations
add_card(s11, Inches(0.8), Inches(1.6), Inches(5.733), Inches(5.1), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=AMBER)
tb_lim = s11.shapes.add_textbox(Inches(1.1), Inches(1.85), Inches(5.1), Inches(4.6))
tflim = tb_lim.text_frame
tflim.word_wrap = True
tflim.margin_left = tflim.margin_top = tflim.margin_right = tflim.margin_bottom = 0

lp = tflim.paragraphs[0]
lp.text = "Current Limitations:"
lp.font.size = Pt(19)
lp.font.bold = True
lp.font.name = 'Trebuchet MS'
lp.font.color.rgb = ROYAL_BLUE

lims = [
    "Unpredictable Market Factors: Stock prices are heavily influenced by news, geopolitics, and investor sentiment not captured in price series.",
    "Linearity Assumption: Linear Regression assumes a straight-line relationship, which cannot capture sudden market turns or cycles.",
    "Lagging Indicators: Moving averages rely on past prices and inherently lag behind rapid market reversals.",
    "Educational Nature: Forecasts are baseline statistical trend projections and must not be treated as financial advice."
]
for item in lims:
    p = tflim.add_paragraph()
    p.text = f"•  {item}"
    p.font.size = Pt(12.5)
    p.font.name = 'Calibri'
    p.font.color.rgb = TEXT_DARK

# Right Column: Future Scope
add_card(s11, Inches(6.8), Inches(1.6), Inches(5.733), Inches(5.1), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=EMERALD)
tb_fut = s11.shapes.add_textbox(Inches(7.1), Inches(1.85), Inches(5.1), Inches(4.6))
tffut = tb_fut.text_frame
tffut.word_wrap = True
tffut.margin_left = tffut.margin_top = tffut.margin_right = tffut.margin_bottom = 0

fp = tffut.paragraphs[0]
fp.text = "Future Scope & Enhancements:"
fp.font.size = Pt(19)
fp.font.bold = True
fp.font.name = 'Trebuchet MS'
fp.font.color.rgb = ROYAL_BLUE

futs = [
    "Advanced ML Models: Implement non-linear regression, Support Vector Regression (SVR), or LSTM neural networks.",
    "News & Sentiment Analysis: Incorporate natural language processing (NLP) to analyze financial news headlines.",
    "Portfolio Tracking: Allow users to track a basket of stocks with multi-asset risk and return metrics.",
    "Custom Alerts: Add email/browser notifications for Golden Crosses and RSI overbought/oversold levels."
]
for item in futs:
    p = tffut.add_paragraph()
    p.text = f"•  {item}"
    p.font.size = Pt(12.5)
    p.font.name = 'Calibri'
    p.font.color.rgb = TEXT_DARK

# =========================================================================
# SLIDE 12: CONCLUSION
# =========================================================================
s12 = prs.slides.add_slide(blank_slide_layout)
add_header_footer(s12, "Conclusion", 12)

# Summary Card
add_card(s12, Inches(1.2), Inches(1.6), Inches(10.933), Inches(2.8), bg_color=WHITE, border_color=BORDER_COLOR, accent_color=PRIMARY_BLUE)
c_box = s12.shapes.add_textbox(Inches(1.6), Inches(1.85), Inches(10.1), Inches(2.3))
ctf = c_box.text_frame
ctf.word_wrap = True
ctf.margin_left = ctf.margin_top = ctf.margin_right = ctf.margin_bottom = 0

cp1 = ctf.paragraphs[0]
cp1.text = "Project Summary:"
cp1.font.size = Pt(20)
cp1.font.bold = True
cp1.font.name = 'Trebuchet MS'
cp1.font.color.rgb = ROYAL_BLUE

cp2 = ctf.add_paragraph()
cp2.text = "StockIQ is an intuitive, explainable stock market analysis dashboard that brings together historical price visualization, standard technical indicators, and Linear Regression trendlines."
cp2.font.size = Pt(14)
cp2.font.name = 'Calibri'
cp2.font.color.rgb = TEXT_DARK

cp3 = ctf.add_paragraph()
cp3.text = "The project successfully demonstrates how foundational Machine Learning concepts and interactive data visualization can be combined to make stock market trends understandable and accessible to students and beginners."
cp3.font.size = Pt(14)
cp3.font.name = 'Calibri'
cp3.font.color.rgb = TEXT_DARK

# Thank you card
add_card(s12, Inches(1.2), Inches(4.7), Inches(10.933), Inches(2.0), bg_color=CARD_BG, border_color=BORDER_COLOR)
ty_box = s12.shapes.add_textbox(Inches(1.6), Inches(4.85), Inches(10.1), Inches(1.7))
tytf = ty_box.text_frame
tytf.word_wrap = True
tytf.margin_left = tytf.margin_top = tytf.margin_right = tytf.margin_bottom = 0

typ1 = tytf.paragraphs[0]
typ1.alignment = PP_ALIGN.CENTER
typ1.text = "THANK YOU!"
typ1.font.size = Pt(36)
typ1.font.bold = True
typ1.font.name = 'Trebuchet MS'
typ1.font.color.rgb = PRIMARY_BLUE

typ2 = tytf.add_paragraph()
typ2.alignment = PP_ALIGN.CENTER
typ2.text = "Questions & Feedback are Welcome"
typ2.font.size = Pt(16)
typ2.font.name = 'Calibri'
typ2.font.color.rgb = TEXT_MUTED

# Save presentation
prs.save(output_pptx)
print(f"Presentation saved successfully to: {output_pptx}")

