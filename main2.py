import streamlit as st
import yfinance as yf

st.title("Stock Price Viewer — Period mode")

ticker_symbol = st.text_input("Enter the company ticker symbol (GOOGL, AAPL, MSFT)", "GOOGL")

if ticker_symbol:
    ticker_data = yf.Ticker(ticker_symbol)
    try:
        # فقط period — هیچ start یا end ای تعیین نشده
        tickerDf = ticker_data.history(period='5y')  # مثلا 5 سال اخیر

        if not tickerDf.empty:
            st.write("Closing Price")
            st.line_chart(tickerDf['Close'])

            st.write("Volume")
            st.line_chart(tickerDf['Volume'])
        else:
            st.warning("No historical data available for this symbol / period.")
    except Exception as e:
        st.error(f"An error occurred: {e}")
else:
    st.info("Please enter a valid symbol")
