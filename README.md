# RegimeLens — Market Regime Detection Dashboard

> A quantitative dashboard that classifies equity markets into **Bull**, **Bear**, or **Neutral** regimes using a multi-signal scoring framework built on four technical indicators.

🔗 **[Live Demo](https://your-app.streamlit.app)** &nbsp;|&nbsp; Built with Python · Streamlit · yfinance · Matplotlib

---

![Dashboard Preview](preview.png)

---

## What is Market Regime Detection?

A market regime describes the underlying condition of the market — whether it is trending upward (bull), trending downward (bear), or moving sideways without conviction (neutral). Identifying the regime is a foundational step in quantitative strategy design: the same trading signal that works brilliantly in a trending bull market can fail badly in a choppy, mean-reverting environment.

Most retail-facing tools rely on a single moving average crossover to define regime. This project takes a more robust approach — four indicators, each measuring a different dimension of market behaviour, vote together to produce a composite regime score.

---

## Indicators Used

| # | Indicator | Dimension Measured | Bullish Condition |
|---|-----------|-------------------|-------------------|
| ① | **MA Crossover** (MA50 / MA200) | Trend direction | Fast MA > Slow MA |
| ② | **RSI** (14-period) | Momentum strength | RSI between 45 and 75 |
| ③ **ADX** (14-period) | Trend conviction | ADX > 25 |
| ④ | **ATR%** (14-period) | Volatility regime | ATR% < 2.0% of price |

### Scoring Logic

Each indicator contributes one vote. The composite score determines the regime:

```
Score 3–4  →  BULLISH TREND
Score 2    →  NEUTRAL / MIXED
Score 0–1  →  BEARISH TREND
```

This majority-vote approach reduces false signals. A single MA crossover in a low-ADX, high-ATR environment (choppy market) would fire incorrectly — the multi-signal framework filters it out.

---

## Why Each Indicator Was Chosen

**MA Crossover** is the foundational trend filter. When the 50-day average crosses above the 200-day (Golden Cross), it signals a medium-term shift in trend direction. It answers: *which way is the market moving?*

**RSI** measures the speed and magnitude of price moves. A reading of 45–75 indicates healthy, sustained buying pressure — neither exhausted (overbought >75) nor capitulating (oversold <30). It answers: *is momentum supporting the trend?*

**ADX** measures trend strength independent of direction. A market can be rising but with very low ADX — meaning price is drifting, not trending. ADX > 25 confirms that a genuine trend exists. It answers: *does the trend have conviction?*

**ATR%** (Average True Range as a percentage of price) normalises daily volatility. High volatility regimes are characterised by erratic price action that makes trend-following unreliable. Low ATR% signals a stable, orderly environment. It answers: *is the environment calm enough to trust the trend?*

---

## Features

- Supports NIFTY 50, NIFTY Bank, SENSEX, S&P 500, NASDAQ, Dow Jones
- Adjustable MA periods, RSI period, and ADX/ATR period via sidebar
- Live regime verdict with composite signal score (0–4)
- 4-panel synchronised chart: Price + MAs, RSI, ADX with DI+/DI−, ATR%
- Bullish crossover markers on price chart
- Regime summary statistics: bull/bear day counts and average daily returns per regime
- `@st.cache_data` for efficient API calls — data refreshes every hour

---

## Tech Stack

```
Python 3.10+
Streamlit        — dashboard framework
yfinance         — market data via Yahoo Finance API
pandas           — data manipulation and indicator computation
matplotlib       — multi-panel chart rendering
numpy            — numerical operations
```

---

## Setup & Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/regimelens.git
cd regimelens

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run market_regime_pro.py
```

The app opens at `http://localhost:8501`

---

## Project Structure

```
regimelens/
├── market_regime_pro.py   # Main application
├── requirements.txt       # Dependencies
├── README.md              # This file
└── preview.png            # Dashboard screenshot
```

---

## Methodology Notes

- All indicators are computed from scratch using pandas — no TA-Lib dependency required
- ATR uses the standard True Range formula: `max(H−L, |H−prev_C|, |L−prev_C|)`
- ADX is derived from smoothed directional movement: DI+ and DI− are included in the chart
- Regime scoring thresholds (RSI 45–75, ADX 25, ATR% 2%) are based on commonly used quantitative parameters and can be adjusted in the sidebar
- Data is sourced from Yahoo Finance via the `yfinance` library — subject to Yahoo's data availability and accuracy

---

## Potential Extensions

- **Backtesting module** — measure portfolio returns during each regime classification
- **Hidden Markov Model** — probabilistic regime detection as an alternative to rule-based scoring
- **Regime-conditioned strategy overlay** — overlay a momentum or mean-reversion strategy that switches based on detected regime
- **Alert system** — notify on regime transitions via email or Telegram

---

## Disclaimer

This project is built for educational and portfolio purposes. It does not constitute financial advice. All market data is sourced from Yahoo Finance and may be subject to delays or inaccuracies.

---

*Built by [Your Name] · [LinkedIn](https://linkedin.com/in/yourprofile) · [GitHub](https://github.com/yourusername)*
