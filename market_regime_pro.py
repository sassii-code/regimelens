import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.gridspec as gridspec
from matplotlib.patches import Patch
from datetime import datetime

# ═══════════════════════════════════════════════════════════
#  PAGE CONFIG
# ═══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="RegimeLens · Market Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ═══════════════════════════════════════════════════════════
#  GLOBAL STYLES
# ═══════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=JetBrains+Mono:wght@300;400;500&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] { font-family: 'Libre Baskerville', Georgia, serif; }
.stApp { background: #080a0f; color: #cdd0d9; }
header[data-testid="stHeader"] { background: transparent !important; }
section[data-testid="stSidebar"] {
    background: #06080c;
    border-right: 1px solid #141720;
}

/* ── Masthead ── */
.masthead {
    border-bottom: 1px solid #1a1d28;
    padding-bottom: 20px;
    margin-bottom: 28px;
}
.masthead-eyebrow {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 4px;
    color: #3d4260;
    text-transform: uppercase;
    margin-bottom: 6px;
}
.masthead-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 3.8rem;
    letter-spacing: 3px;
    color: #e8eaf2;
    line-height: 1;
    margin: 0;
}
.masthead-title span { color: #c9a96e; }
.masthead-meta {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: #3d4260;
    margin-top: 8px;
    letter-spacing: 1px;
}

/* ── Regime verdict banner ── */
.verdict {
    border: 1px solid;
    border-radius: 4px;
    padding: 16px 24px;
    margin-bottom: 28px;
    display: flex;
    align-items: center;
    gap: 16px;
}
.verdict-bull {
    background: rgba(163, 209, 163, 0.05);
    border-color: rgba(163, 209, 163, 0.25);
}
.verdict-bear {
    background: rgba(209, 130, 130, 0.05);
    border-color: rgba(209, 130, 130, 0.25);
}
.verdict-neutral {
    background: rgba(209, 190, 130, 0.05);
    border-color: rgba(209, 190, 130, 0.25);
}
.verdict-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    opacity: 0.6;
}
.verdict-text {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 2rem;
    letter-spacing: 2px;
    line-height: 1;
}
.verdict-bull .verdict-text  { color: #a3d1a3; }
.verdict-bear .verdict-text  { color: #d18282; }
.verdict-neutral .verdict-text { color: #d1be82; }
.verdict-score {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    color: #5a5f7a;
    margin-left: auto;
}

/* ── Stat cards ── */
.stat-row { display: flex; gap: 12px; margin-bottom: 24px; }
.stat-card {
    flex: 1;
    background: #0c0e16;
    border: 1px solid #141720;
    border-radius: 4px;
    padding: 16px 18px;
    position: relative;
    overflow: hidden;
}
.stat-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
}
.stat-card.bull::before  { background: #a3d1a3; }
.stat-card.bear::before  { background: #d18282; }
.stat-card.gold::before  { background: #c9a96e; }
.stat-card.blue::before  { background: #7ea8d1; }
.stat-card.neutral::before { background: #5a5f7a; }

.stat-indicator {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #3d4260;
    margin-bottom: 8px;
}
.stat-value {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.8rem;
    letter-spacing: 1px;
    color: #e8eaf2;
    line-height: 1;
}
.stat-signal {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.65rem;
    margin-top: 4px;
}
.sig-bull   { color: #a3d1a3; }
.sig-bear   { color: #d18282; }
.sig-neutral{ color: #c9a96e; }

/* ── Section headers ── */
.section-head {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #3d4260;
    border-bottom: 1px solid #141720;
    padding-bottom: 8px;
    margin-bottom: 16px;
}

/* ── Sidebar ── */
.sidebar-head {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.3rem;
    letter-spacing: 2px;
    color: #c9a96e;
    margin-bottom: 4px;
}
.sidebar-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.6rem;
    color: #3d4260;
    letter-spacing: 2px;
    margin-bottom: 20px;
}

/* ── Legend table ── */
.legend-row {
    display: flex;
    justify-content: space-between;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    color: #5a5f7a;
    padding: 5px 0;
    border-bottom: 1px solid #141720;
}
.legend-row:last-child { border-bottom: none; }

/* Streamlit overrides */
div[data-testid="stSelectbox"] label,
div[data-testid="stSlider"] label,
div[data-testid="stDateInput"] label {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.65rem !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    color: #3d4260 !important;
}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  INDICATOR FUNCTIONS
# ═══════════════════════════════════════════════════════════
def compute_rsi(series, period=14):
    delta = series.diff()
    gain  = delta.clip(lower=0).rolling(period).mean()
    loss  = (-delta.clip(upper=0)).rolling(period).mean()
    rs    = gain / loss
    return 100 - (100 / (1 + rs))

def compute_atr(high, low, close, period=14):
    tr = pd.concat([
        high - low,
        (high - close.shift()).abs(),
        (low  - close.shift()).abs(),
    ], axis=1).max(axis=1)
    return tr.rolling(period).mean()

def compute_adx(high, low, close, period=14):
    up   = high.diff()
    down = -low.diff()
    plus_dm  = np.where((up > down) & (up > 0), up, 0.0)
    minus_dm = np.where((down > up) & (down > 0), down, 0.0)
    atr = compute_atr(high, low, close, period)
    plus_di  = 100 * pd.Series(plus_dm,  index=close.index).rolling(period).mean() / atr
    minus_di = 100 * pd.Series(minus_dm, index=close.index).rolling(period).mean() / atr
    dx  = (100 * (plus_di - minus_di).abs() / (plus_di + minus_di)).rolling(period).mean()
    return dx, plus_di, minus_di

def regime_score(ma_bull, rsi_val, adx_val, atr_pct):
    """Score 0-4 bullish signals → regime label"""
    score = 0
    if ma_bull:                      score += 1
    if 45 < rsi_val < 75:            score += 1
    if adx_val > 25:                 score += 1
    if atr_pct < 2.0:                score += 1   # low vol = calm trend
    if score >= 3:   return "BULLISH TREND",   score, "bull"
    elif score == 2: return "NEUTRAL / MIXED", score, "neutral"
    else:            return "BEARISH TREND",   score, "bear"


# ═══════════════════════════════════════════════════════════
#  SIDEBAR
# ═══════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown('<div class="sidebar-head">◈ REGIMELENS</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">CONFIGURATION PANEL</div>', unsafe_allow_html=True)

    ticker = st.selectbox("Index", [
        "^NSEI", "^NSEBANK", "^BSESN", "^GSPC", "^IXIC", "^DJI"
    ], format_func=lambda x: {
        "^NSEI":    "NIFTY 50",
        "^NSEBANK": "NIFTY Bank",
        "^BSESN":   "SENSEX",
        "^GSPC":    "S&P 500",
        "^IXIC":    "NASDAQ",
        "^DJI":     "Dow Jones",
    }[x])

    start_date = st.date_input("Start Date", value=pd.Timestamp("2020-01-01"))

    st.markdown("---")
    st.markdown("**MA CROSSOVER**")
    ma_fast = st.slider("Fast MA", 20, 100, 50, 5)
    ma_slow = st.slider("Slow MA", 100, 300, 200, 10)

    st.markdown("**RSI**")
    rsi_period = st.slider("RSI Period", 7, 21, 14)

    st.markdown("**ADX / ATR**")
    adx_period = st.slider("ADX / ATR Period", 7, 21, 14)

    st.markdown("---")
    st.markdown("""
    <div style='font-family:JetBrains Mono,monospace;font-size:0.6rem;color:#3d4260;line-height:1.8'>
    INDICATORS USED<br>
    ① MA Crossover — Trend direction<br>
    ② RSI — Momentum strength<br>
    ③ ADX — Trend conviction<br>
    ④ ATR — Volatility regime
    </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  DATA
# ═══════════════════════════════════════════════════════════
TICKER_NAMES = {
    "^NSEI":"NIFTY 50","^NSEBANK":"NIFTY Bank","^BSESN":"SENSEX",
    "^GSPC":"S&P 500","^IXIC":"NASDAQ","^DJI":"Dow Jones",
}

FALLBACKS = {"^NSEI": "NIFTYBEES.NS", "^BSESN": "SENSEXBEES.NS"}

@st.cache_data(ttl=3600)
def load(ticker, start):
    attempts = [ticker] + ([FALLBACKS[ticker]] if ticker in FALLBACKS else [])
    for sym in attempts:
        df = yf.download(sym, start=start, progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        if df.empty:
            continue
        df = df[["Open", "High", "Low", "Close", "Volume"]].dropna()
        if df.empty:
            continue
        for col in df.columns:
            df[col] = df[col].squeeze()
        df.attrs["source"] = sym
        return df
    raise ValueError(f"No data returned for {ticker}")

with st.spinner("Fetching data…"):
    try:
        df = load(ticker, start_date)
    except ValueError:
        st.error(f"Couldn't fetch data for {TICKER_NAMES[ticker]}. "
                 "Yahoo Finance may be rate-limiting this symbol — try another index or retry shortly.")
        st.stop()
# Indicators
df[f"MA{ma_fast}"] = df["Close"].rolling(ma_fast).mean()
df[f"MA{ma_slow}"] = df["Close"].rolling(ma_slow).mean()
df["RSI"]          = compute_rsi(df["Close"], rsi_period)
df["ATR"]          = compute_atr(df["High"], df["Low"], df["Close"], adx_period)
df["ATR_pct"]      = df["ATR"] / df["Close"] * 100
df["ADX"], df["DI+"], df["DI-"] = compute_adx(df["High"], df["Low"], df["Close"], adx_period)
df["MA_Bull"]      = df[f"MA{ma_fast}"] > df[f"MA{ma_slow}"]
df = df.dropna()

# Latest values
price      = float(df["Close"].iloc[-1])
prev_price = float(df["Close"].iloc[-2])
chg_pct    = (price - prev_price) / prev_price * 100
rsi_now    = float(df["RSI"].iloc[-1])
adx_now    = float(df["ADX"].iloc[-1])
atr_pct_now= float(df["ATR_pct"].iloc[-1])
ma_bull_now= bool(df["MA_Bull"].iloc[-1])
ma_spread  = (float(df[f"MA{ma_fast}"].iloc[-1]) - float(df[f"MA{ma_slow}"].iloc[-1])) / float(df[f"MA{ma_slow}"].iloc[-1]) * 100

verdict, score, regime_type = regime_score(ma_bull_now, rsi_now, adx_now, atr_pct_now)


# ═══════════════════════════════════════════════════════════
#  MASTHEAD
# ═══════════════════════════════════════════════════════════
st.markdown(f"""
<div class="masthead">
  <div class="masthead-eyebrow">QUANTITATIVE MARKET INTELLIGENCE</div>
  <div class="masthead-title">REGIME<span>LENS</span></div>
  <div class="masthead-meta">
    {TICKER_NAMES[ticker]} &nbsp;·&nbsp;
    MA{ma_fast}/MA{ma_slow} · RSI{rsi_period} · ADX{adx_period} · ATR{adx_period} &nbsp;·&nbsp;
    {datetime.now().strftime("%d %B %Y, %H:%M")}
  </div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  VERDICT BANNER
# ═══════════════════════════════════════════════════════════
arrow = "▲" if chg_pct >= 0 else "▼"
chg_color = "#a3d1a3" if chg_pct >= 0 else "#d18282"
bullets = "●" * score + "○" * (4 - score)

st.markdown(f"""
<div class="verdict verdict-{regime_type}">
  <div>
    <div class="verdict-label">Current Regime</div>
    <div class="verdict-text">{verdict}</div>
  </div>
  <div style="border-left:1px solid #1a1d28;padding-left:20px">
    <div class="verdict-label">Last Price</div>
    <div style="font-family:'Bebas Neue',sans-serif;font-size:1.8rem;letter-spacing:1px;color:#e8eaf2">
      {price:,.0f}
      <span style="font-size:1rem;color:{chg_color}"> {arrow} {abs(chg_pct):.2f}%</span>
    </div>
  </div>
  <div class="verdict-score">
    SIGNAL SCORE &nbsp; {bullets}<br>
    {score} / 4 indicators bullish
  </div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  4 INDICATOR CARDS
# ═══════════════════════════════════════════════════════════
def sig(condition_bull, condition_bear, bull_txt, bear_txt, neutral_txt):
    if condition_bull:   return f'<span class="sig-bull">▲ {bull_txt}</span>'
    elif condition_bear: return f'<span class="sig-bear">▼ {bear_txt}</span>'
    else:                return f'<span class="sig-neutral">◆ {neutral_txt}</span>'

ma_sig  = sig(ma_bull_now, not ma_bull_now, "Golden Cross — Uptrend", "Death Cross — Downtrend", "")
rsi_sig = sig(rsi_now > 50 and rsi_now < 70, rsi_now < 45 or rsi_now > 75,
              "Bullish momentum", "Bearish / Extreme", "Neutral zone")
adx_sig = sig(adx_now > 25 and ma_bull_now, adx_now > 25 and not ma_bull_now,
              "Strong trend", "Strong down-trend", "Weak / Ranging")
atr_sig = sig(atr_pct_now < 1.5, atr_pct_now > 2.5,
              "Low volatility", "High volatility", "Moderate volatility")

ma_color  = "bull" if ma_bull_now else "bear"
rsi_color = "bull" if 50 < rsi_now < 70 else ("bear" if rsi_now > 75 or rsi_now < 40 else "neutral")
adx_color = "gold"
atr_color = "blue"

st.markdown(f"""
<div class="stat-row">
  <div class="stat-card {ma_color}">
    <div class="stat-indicator">① MA Crossover</div>
    <div class="stat-value">{ma_spread:+.2f}%</div>
    <div class="stat-signal">{ma_sig}</div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.58rem;color:#3d4260;margin-top:6px">
      MA{ma_fast} vs MA{ma_slow} spread
    </div>
  </div>
  <div class="stat-card {rsi_color}">
    <div class="stat-indicator">② RSI ({rsi_period})</div>
    <div class="stat-value">{rsi_now:.1f}</div>
    <div class="stat-signal">{rsi_sig}</div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.58rem;color:#3d4260;margin-top:6px">
      Overbought &gt;70 · Oversold &lt;30
    </div>
  </div>
  <div class="stat-card {adx_color}">
    <div class="stat-indicator">③ ADX ({adx_period})</div>
    <div class="stat-value">{adx_now:.1f}</div>
    <div class="stat-signal">{adx_sig}</div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.58rem;color:#3d4260;margin-top:6px">
      Trending &gt;25 · Strong &gt;40
    </div>
  </div>
  <div class="stat-card {atr_color}">
    <div class="stat-indicator">④ ATR % ({adx_period})</div>
    <div class="stat-value">{atr_pct_now:.2f}%</div>
    <div class="stat-signal">{atr_sig}</div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.58rem;color:#3d4260;margin-top:6px">
      Daily range as % of price
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
#  CHARTS
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="section-label">CHART ANALYSIS</div>', unsafe_allow_html=True)

BG       = "#080a0f"
PANEL    = "#0c0e16"
GRID     = "#141720"
TEXT     = "#5a5f7a"
PRICE_C  = "#cdd0d9"
MA_F_C   = "#7ea8d1"
MA_S_C   = "#c9a96e"
BULL_C   = "#a3d1a3"
BEAR_C   = "#d18282"
RSI_C    = "#b8a8d1"
ADX_C    = "#c9a96e"
ATR_C    = "#7ea8d1"

fig = plt.figure(figsize=(14, 11), facecolor=BG)
gs  = gridspec.GridSpec(4, 1, figure=fig, hspace=0.06,
                        height_ratios=[4, 1.3, 1.3, 1.3])

# ── Panel 1: Price + MAs ──────────────────────────────────
ax1 = fig.add_subplot(gs[0])
ax1.set_facecolor(PANEL)

ax1.fill_between(df.index, df["Close"],
                 where=df["MA_Bull"], color=BULL_C, alpha=0.06, zorder=1)
ax1.fill_between(df.index, df["Close"],
                 where=~df["MA_Bull"], color=BEAR_C, alpha=0.06, zorder=1)

ax1.plot(df["Close"],          color=PRICE_C, lw=1.3, label="Close",          zorder=3)
ax1.plot(df[f"MA{ma_fast}"],   color=MA_F_C,  lw=1.5, linestyle="--",
         label=f"MA{ma_fast}", alpha=0.9, zorder=4)
ax1.plot(df[f"MA{ma_slow}"],   color=MA_S_C,  lw=1.5, linestyle="--",
         label=f"MA{ma_slow}", alpha=0.9, zorder=4)

# Crossover markers
cross_up   = df["MA_Bull"] & ~df["MA_Bull"].shift(1).fillna(False)
cross_down = ~df["MA_Bull"] & df["MA_Bull"].shift(1).fillna(False)
ax1.scatter(df.index[cross_up],   df["Close"][cross_up],
            color=BULL_C, s=55, zorder=6)
ax1.scatter(df.index[cross_down], df["Close"][cross_down],
            color=BEAR_C, s=55, zorder=6)

ax1.set_ylabel("Price", color=TEXT, fontsize=8, fontfamily="monospace")
ax1.legend(loc="upper left", fontsize=7.5, facecolor=PANEL,
           edgecolor=GRID, labelcolor=PRICE_C)
ax1.tick_params(labelbottom=False, colors=TEXT, labelsize=7)
ax1.yaxis.grid(True, color=GRID, lw=0.5)
ax1.set_axisbelow(True)
for sp in ax1.spines.values(): sp.set_edgecolor(GRID)

# Title inside chart
ax1.text(0.01, 0.97, f"{TICKER_NAMES[ticker]} — Price & MA Crossover",
         transform=ax1.transAxes, fontsize=8, color=TEXT,
         va="top", fontfamily="monospace")

# ── Panel 2: RSI ─────────────────────────────────────────
ax2 = fig.add_subplot(gs[1], sharex=ax1)
ax2.set_facecolor(PANEL)
ax2.plot(df["RSI"], color=RSI_C, lw=1.2)
ax2.axhline(70, color=BEAR_C, lw=0.7, linestyle=":")
ax2.axhline(50, color=GRID,   lw=0.7, linestyle="-")
ax2.axhline(30, color=BULL_C, lw=0.7, linestyle=":")
ax2.fill_between(df.index, df["RSI"], 70, where=df["RSI"] > 70,
                 color=BEAR_C, alpha=0.15)
ax2.fill_between(df.index, df["RSI"], 30, where=df["RSI"] < 30,
                 color=BULL_C, alpha=0.15)
ax2.set_ylim(0, 100)
ax2.set_yticks([30, 50, 70])
ax2.tick_params(labelbottom=False, colors=TEXT, labelsize=7)
ax2.yaxis.grid(True, color=GRID, lw=0.5)
ax2.set_axisbelow(True)
for sp in ax2.spines.values(): sp.set_edgecolor(GRID)
ax2.text(0.01, 0.85, f"RSI ({rsi_period})",
         transform=ax2.transAxes, fontsize=7.5, color=TEXT, fontfamily="monospace")

# ── Panel 3: ADX ─────────────────────────────────────────
ax3 = fig.add_subplot(gs[2], sharex=ax1)
ax3.set_facecolor(PANEL)
ax3.plot(df["ADX"],  color=ADX_C, lw=1.2, label="ADX")
ax3.plot(df["DI+"],  color=BULL_C, lw=0.8, alpha=0.7, label="DI+")
ax3.plot(df["DI-"],  color=BEAR_C, lw=0.8, alpha=0.7, label="DI−")
ax3.axhline(25, color=GRID, lw=0.7, linestyle=":")
ax3.set_ylim(0, df["ADX"].quantile(0.98) * 1.2)
ax3.legend(loc="upper right", fontsize=6.5, facecolor=PANEL,
           edgecolor=GRID, labelcolor=TEXT, ncol=3)
ax3.tick_params(labelbottom=False, colors=TEXT, labelsize=7)
ax3.yaxis.grid(True, color=GRID, lw=0.5)
ax3.set_axisbelow(True)
for sp in ax3.spines.values(): sp.set_edgecolor(GRID)
ax3.text(0.01, 0.85, f"ADX ({adx_period})",
         transform=ax3.transAxes, fontsize=7.5, color=TEXT, fontfamily="monospace")

# ── Panel 4: ATR% ────────────────────────────────────────
ax4 = fig.add_subplot(gs[3], sharex=ax1)
ax4.set_facecolor(PANEL)
ax4.fill_between(df.index, df["ATR_pct"], color=ATR_C, alpha=0.25)
ax4.plot(df["ATR_pct"], color=ATR_C, lw=1.1)
ax4.axhline(df["ATR_pct"].mean(), color=GRID, lw=0.7, linestyle=":")
ax4.tick_params(colors=TEXT, labelsize=7)
ax4.yaxis.grid(True, color=GRID, lw=0.5)
ax4.set_axisbelow(True)
for sp in ax4.spines.values(): sp.set_edgecolor(GRID)
ax4.text(0.01, 0.85, f"ATR% ({adx_period}) — Volatility",
         transform=ax4.transAxes, fontsize=7.5, color=TEXT, fontfamily="monospace")
ax4.xaxis.set_major_formatter(mdates.DateFormatter("%b '%y"))
ax4.xaxis.set_major_locator(mdates.MonthLocator(interval=4))
plt.setp(ax4.xaxis.get_majorticklabels(), rotation=30, ha="right", color=TEXT, fontsize=7)

fig.tight_layout()
st.pyplot(fig)


# ═══════════════════════════════════════════════════════════
#  INDICATOR LEGEND TABLE
# ═══════════════════════════════════════════════════════════
st.markdown("---")
st.markdown('<div class="section-label">INDICATOR REFERENCE</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class="legend-row"><span>① MA Crossover</span><span>Fast MA > Slow MA = uptrend</span></div>
    <div class="legend-row"><span>② RSI 45–70</span><span>Bullish momentum, not overbought</span></div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="legend-row"><span>③ ADX > 25</span><span>Trend has conviction, not ranging</span></div>
    <div class="legend-row"><span>④ ATR% < 2%</span><span>Calm volatility, stable trend</span></div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style='font-family:JetBrains Mono,monospace;font-size:0.6rem;color:#3d4260;
text-align:center;margin-top:20px;letter-spacing:1px;'>
Data via Yahoo Finance · For analytical purposes only · Not financial advice
</div>
""", unsafe_allow_html=True)
