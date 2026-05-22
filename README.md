# 📈 Real-Time Stock Market Dashboard

A lightweight, real-time stock market tracking application built with Python and Streamlit. This dashboard fetches live stock quotes using the Finnhub API and provides a dynamic, auto-updating visualization of price movements using Plotly.

## ✨ Features

* **Real-Time Data:** Fetches the latest stock price and daily percentage change every 10 seconds.
* **Dynamic Charting:** Interactive line charts using Plotly that update live without reloading the page.
* **Customizable Ticker:** Easily switch between different stocks via the sidebar (e.g., AAPL, TSLA, MSFT).
* **Session Memory:** Keeps track of historical price data during your active session to visualize trends over time.

## 🛠️ Tech Stack

* **[Streamlit](https://streamlit.io/):** For building the interactive web UI.
* **[Pandas](https://pandas.pydata.org/):** For state management and data structuring.
* **[Plotly](https://plotly.com/python/):** For rendering the live interactive charts.
* **[Finnhub API](https://finnhub.io/):** For fetching live market data.

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3.7+ installed on your machine. 

### 1. Clone the repository

```bash
git clone https://github.com/asish915/REAL-TIME-STOCK-MARKET-PREDICTION.git
cd REAL-TIME-STOCK-MARKET-PREDICTION
```

### 2. Install dependencies

Install the required Python packages using pip:

```bash
pip install streamlit pandas plotly requests
```

### 3. API Key Configuration

This app uses the Finnhub API. You will need a free API key to fetch data.

- Sign up for a free API key at [Finnhub.io](https://finnhub.io/).
- Open `app.py` in your code editor.
- Locate the `API_KEY` variable and replace the placeholder with your actual key:

```python
API_KEY = "your_finnhub_api_key_here"
```

⚠️ **Security Note:** Never commit your actual API keys to a public GitHub repository. For production apps, consider using Streamlit's `st.secrets` or environment variables to manage your keys securely.

### 4. Run the Application

Start the Streamlit server:

```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`.

## ⚙️ How It Works

- **Infinite Loop:** The script utilizes an infinite `while True:` loop paired with `time.sleep(10)` to continuously poll the Finnhub API while respecting free-tier rate limits.

- **UI Placeholders:** `st.empty()` is used to overwrite the specific metric and chart containers, preventing the app from stacking new charts endlessly down the page.

- **Session State:** `st.session_state` stores the continuous time-series data as long as the tab remains open. Changing the ticker symbol automatically resets this history.

## 📝 License

This project is open-source and available under the MIT License.
