# 📈 Real-Time Stock Market Prediction

A comprehensive Python-based application for real-time stock market analysis, prediction, and interactive visualization. This project leverages machine learning models and live market data to provide actionable insights for stock price prediction and portfolio management.

---

## ✨ Features

- **Real-Time Data Fetching**: Integrates with Finnhub API for live stock market data
- **Interactive Dashboard**: Beautiful web-based interface using Streamlit with Plotly visualizations
- **Machine Learning Models**: Multiple prediction models including LSTM, Linear Regression, and Moving Averages
- **Technical Analysis**: Comprehensive technical indicators (RSI, MACD, Bollinger Bands, etc.)
- **Price Predictions**: Forecasts future stock prices with confidence intervals
- **Multi-Stock Support**: Analyze multiple stocks simultaneously
- **Performance Metrics**: Detailed model evaluation with accuracy, precision, and recall
- **Data Caching**: Efficient data management to reduce API calls
- **Risk Analysis**: Portfolio volatility and risk assessment tools

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.8+ |
| **Web Framework** | Streamlit |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Plotly, Matplotlib |
| **ML/AI** | TensorFlow, Keras, Scikit-learn |
| **API** | Finnhub Stock API |
| **Database** | SQLite (optional) |

---

## 📋 Prerequisites

- Python 3.8 or higher
- Finnhub API Key ([Get it free](https://finnhub.io/))
- pip package manager

---

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/asish915/REAL-TIME-STOCK-MARKET-PREDICTION.git
cd REAL-TIME-STOCK-MARKET-PREDICTION
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Key
Create a `.env` file in the root directory:
```
FINNHUB_API_KEY=your_api_key_here
```

---

## 💻 Usage

### Run the Interactive Dashboard
```bash
streamlit run dashboard.py
```
The application will open in your default browser at `http://localhost:8501`

### Run Data Collection Script
```bash
python data_collection.py --ticker AAPL --days 365
```

### Train Prediction Models
```bash
python train_models.py --ticker AAPL --model lstm
```

### Get Price Predictions
```bash
python predict.py --ticker AAPL --days 30
```

### Run Technical Analysis
```bash
python technical_analysis.py --ticker AAPL
```

---

## 📁 Project Structure

```
REAL-TIME-STOCK-MARKET-PREDICTION/
├── dashboard.py                 # Main Streamlit web application
├── data_collection.py           # Script to fetch and store stock data
├── train_models.py              # ML model training pipeline
├── predict.py                   # Price prediction engine
├── technical_analysis.py        # Technical indicators calculator
├── utils/
│   ├── data_processor.py        # Data preprocessing utilities
│   ├── api_handler.py           # Finnhub API wrapper
│   └── config.py                # Configuration constants
├── models/
│   ├── lstm_model.h5            # Trained LSTM model
│   ├── lr_model.pkl             # Linear Regression model
│   └── rf_model.pkl             # Random Forest model
├── data/
│   └── stock_data.csv           # Historical stock data
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
└── README.md                    # This file
```

---

## 🤖 Prediction Models

### 1. LSTM (Long Short-Term Memory)
- **Best for**: Long-term trend prediction
- **Accuracy**: ~75-85%
- **Training Time**: 5-15 minutes per stock

### 2. Linear Regression
- **Best for**: Simple linear trends
- **Accuracy**: ~60-70%
- **Training Time**: Seconds

### 3. Random Forest
- **Best for**: Capturing non-linear patterns
- **Accuracy**: ~70-80%
- **Training Time**: 1-3 minutes

### 4. Moving Averages (MA)
- **Best for**: Short-term momentum
- **Accuracy**: ~65-75%
- **Training Time**: Instant

---

## 📊 Technical Indicators

| Indicator | Description | Use Case |
|-----------|------------|----------|
| **RSI** | Relative Strength Index | Overbought/Oversold detection |
| **MACD** | Moving Average Convergence | Trend direction and momentum |
| **Bollinger Bands** | Volatility bands | Support/resistance levels |
| **SMA** | Simple Moving Average | Trend identification |
| **EMA** | Exponential Moving Average | Recent trend emphasis |
| **ATR** | Average True Range | Volatility measurement |
| **Volume** | Trading volume | Trend confirmation |

---

## 📈 Example Usage

### Dashboard Interface
```
1. Enter a stock ticker (e.g., AAPL, GOOGL, TSLA)
2. View real-time price and percentage change
3. See interactive price charts with 10-second updates
4. Check technical indicators
5. View ML predictions for next 7/30/90 days
```

### Python Script
```python
from predict import StockPredictor

predictor = StockPredictor(api_key="your_key", ticker="AAPL")
forecast = predictor.predict(days=30)
print(forecast)
```

---

## 📊 Model Performance Metrics

Models are evaluated using:
- **Mean Absolute Error (MAE)**
- **Root Mean Squared Error (RMSE)**
- **Mean Absolute Percentage Error (MAPE)**
- **R² Score**
- **Sharpe Ratio** (risk-adjusted returns)

---

## ⚠️ Important Disclaimer

**This tool is for educational and research purposes only.** 

- ❌ **NOT financial advice** - Do not make investment decisions based solely on this tool
- ❌ **No guarantee** - Past performance does not guarantee future results
- ❌ **Market risks** - Stock market is highly volatile and unpredictable
- ✅ **Use responsibly** - Combine with professional financial advice
- ✅ **Verify data** - Always cross-check with official sources

**Always consult a qualified financial advisor before making investment decisions.**

---

## 🔑 API Keys

### Finnhub API
1. Visit [finnhub.io](https://finnhub.io/)
2. Sign up for a free account
3. Get your API key
4. Add to `.env` file

**Free Plan Limits**: 60 API calls/minute

---

## 🐛 Troubleshooting

### Issue: "Invalid API Key"
- ✅ Check `.env` file for correct API key
- ✅ Verify API key is not expired
- ✅ Ensure no extra spaces in key

### Issue: "No module named 'streamlit'"
```bash
pip install -r requirements.txt --upgrade
```

### Issue: "Ticker not found"
- ✅ Verify ticker symbol is correct (e.g., AAPL not Apple)
- ✅ Check if stock exchange is supported by Finnhub
- ✅ Try another ticker to verify API connection

### Issue: "Rate limit exceeded"
- ✅ Wait a few minutes before making new requests
- ✅ Upgrade to paid Finnhub plan for higher limits
- ✅ Increase delay between API calls

---

## 📦 Requirements

See `requirements.txt`:
```
streamlit==1.28.0
pandas==2.0.3
numpy==1.24.3
plotly==5.16.1
requests==2.31.0
tensorflow==2.13.0
keras==2.13.0
scikit-learn==1.3.0
python-dotenv==1.0.0
ta==0.10.2
```

---

## 🤝 Contributing

Contributions are welcome! Follow these steps:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** changes (`git commit -m 'Add amazing feature'`)
4. **Push** to branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Guidelines
- Follow PEP 8 code style
- Add docstrings to functions
- Include unit tests for new features
- Update README with new functionality
- Test on multiple Python versions

---

## 📄 License

This project is licensed under the **MIT License** - see [LICENSE](LICENSE) file for details.

---

## 📧 Contact & Support

- **Author**: Asish Kumar
- **GitHub**: [@asish915](https://github.com/asish915)
- **Issues**: [Report a bug](https://github.com/asish915/REAL-TIME-STOCK-MARKET-PREDICTION/issues)
- **Discussions**: [Join community](https://github.com/asish915/REAL-TIME-STOCK-MARKET-PREDICTION/discussions)

---

## 🙏 Acknowledgments

- [Finnhub](https://finnhub.io/) for stock market data API
- [Streamlit](https://streamlit.io/) for web framework
- [TensorFlow](https://www.tensorflow.org/) for deep learning
- Community for feedback and contributions

---

## 📚 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Machine Learning Guide](https://developers.google.com/machine-learning)
- [Stock Market Analysis Tutorial](https://www.investopedia.com/terms/t/technicalanalysis.asp)
- [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)

---

## 🔄 Roadmap

- [ ] Add more ML models (XGBoost, Prophet)
- [ ] Historical backtesting feature
- [ ] Portfolio optimization
- [ ] Real-time alerts and notifications
- [ ] Mobile application
- [ ] Database integration (PostgreSQL)
- [ ] WebSocket for true real-time updates
- [ ] Advanced risk metrics

---

## 📝 Changelog

### Version 1.0.0 (2024-05-22)
- Initial release
- Streamlit dashboard
- LSTM and Linear Regression models
- Real-time data fetching
- Technical indicators

---

**⭐ If you find this project helpful, please consider giving it a star on GitHub!**

---

*Last Updated: May 22, 2024*
