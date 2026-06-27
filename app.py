
import streamlit as st
import yfinance as yf
import plotly.express as px

st.set_page_config(page_title="Stock Dashboard", layout="wide")
st.title("📈 Real-Time Stock Market Dashboard")

ticker_symbol = st.sidebar.text_input("Enter Stock Ticker:", "AAPL").upper()

try:
    stock_data = yf.Ticker(ticker_symbol)
    df = stock_data.history(period="1mo")

    if df.empty:
        st.error("No Data Found.")
    else:
        last_close = df['Close'].iloc[-1]
        st.metric(label=f"{ticker_symbol} Closing Price", value=f"${last_close:.2f}")
        fig = px.line(df, x=df.index, y='Close', title=f"{ticker_symbol} Price Chart")
        st.plotly_chart(fig, use_container_width=True)
except Exception as e:
    st.error(f"Error: {e}")