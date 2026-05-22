import streamlit as st
import pandas as pd
import plotly.graph_objs as go
import requests
import time

# 1. Page Configuration
st.set_page_config(page_title="Live Stock Dashboard", layout="wide")
st.title("📈 Real-Time Stock Market Dashboard")

# 2. Sidebar & API Configuration
st.sidebar.header("Dashboard Settings")
API_KEY = "d887pc1r01qq4341v9k0d887pc1r01qq4341v9kg"  # Replace with your Finnhub API Key
TICKER = st.sidebar.text_input("Enter Stock Ticker", value="AAPL").upper()

# 3. UI Placeholders
# We use st.empty() so we can overwrite these areas in our loop without creating a new chart every time
metric_placeholder = st.empty()
chart_placeholder = st.empty()

# 4. Data Fetching Function
def fetch_data(ticker):
    """Fetches the current stock quote from Finnhub."""
    url = f"https://finnhub.io/api/v1/quote?symbol={ticker}&token={API_KEY}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"Error fetching data: {e}")
    return None

# 5. State Management
# Keep track of historical prices during the active session to draw the line chart
if 'history' not in st.session_state:
    st.session_state.history = pd.DataFrame(columns=['Time', 'Price'])

# Reset history if the user changes the ticker
if 'current_ticker' not in st.session_state or st.session_state.current_ticker != TICKER:
    st.session_state.history = pd.DataFrame(columns=['Time', 'Price'])
    st.session_state.current_ticker = TICKER

# 6. Live Update Loop
while True:
    data = fetch_data(TICKER)
    
    if data and 'c' in data and data['c'] != 0: 
        current_price = data['c']      # Current price
        percent_change = data['dp']    # Daily percent change
        current_time = pd.Timestamp.now()
        
        # Append new data to our session history
        new_row = pd.DataFrame({'Time': [current_time], 'Price': [current_price]})
        st.session_state.history = pd.concat([st.session_state.history, new_row], ignore_index=True)
        
        # Update the Metric Box
        with metric_placeholder.container():
            st.metric(
                label=f"{TICKER} Current Price", 
                value=f"${current_price:.2f}",
                delta=f"{percent_change:.2f}%"
            )
        
        # Update the Chart
        fig = go.Figure(data=go.Scatter(
            x=st.session_state.history['Time'], 
            y=st.session_state.history['Price'], 
            mode='lines+markers',
            line=dict(color='#00FF00', width=2),
            marker=dict(size=6)
        ))
        
        fig.update_layout(
            template="plotly_dark", 
            title=f"Live Price: {TICKER}", 
            xaxis_title="Time", 
            yaxis_title="Price (USD)",
            height=500
        )
        
        chart_placeholder.plotly_chart(fig, use_container_width=True)
        
    else:
        with metric_placeholder.container():
            st.warning("Waiting for valid data. Check your API key or ticker symbol.")
        
    # Pause for 10 seconds before fetching again to respect API rate limits
    time.sleep(10)