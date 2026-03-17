import streamlit as st
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

from workflow import graph

st.set_page_config(page_title="Crypto Analysis Agent", page_icon="📈", layout="wide")

st.title("📈 AI Crypto Analysis Agent")
st.markdown("Analyze any cryptocurrency using AI agents that fetch news, gauge sentiment, check prices, and assess risk.")

coin = st.text_input("Enter a Cryptocurrency (e.g., bitcoin, ethereum, solana):", value="bitcoin")

if st.button("Run Analysis"):
    st.info(f"Starting analysis for **{coin.capitalize()}**...")
    
    initial_state = {"coin": coin.lower()}
    
    with st.spinner("Agents are gathering data and analyzing..."):
        try:
            final_state = graph.invoke(initial_state)
            
            st.success("Analysis Complete!")
            
            tab1, tab2, tab3, tab4 = st.tabs(["Final Report", "Risk Assessment", "Sentiment", "Price Data"])
            
            with tab1:
                st.markdown(final_state.get("report", "No report generated."))
                
            with tab2:
                st.markdown(final_state.get("risk", "No risk assessment available."))
                
            with tab3:
                st.subheader("Sentiment Analysis")
                st.write(final_state.get("sentiment", "No sentiment data available."))
                
                st.subheader("Recent News")
                news = final_state.get("news", [])
                if isinstance(news, list) and len(news) > 0:
                    for item in news:
                        st.write(f"- [{item.get('title', 'Link')}]({item.get('url', '#')})")
                else:
                    st.write(str(news))
                    
            with tab4:
                st.subheader("7-Day Price History")
                prices = final_state.get("price", [])
                if isinstance(prices, list) and len(prices) > 0:
                    df = pd.DataFrame(prices)
                    if 'timestamp' in df.columns and 'price' in df.columns:
                        df['date'] = pd.to_datetime(df['timestamp'], unit='ms')
                        df = df.set_index('date')
                        st.line_chart(df['price'])
                    else:
                        st.write(prices)
                else:
                    st.write("No price data available.")
        except Exception as e:
            st.error(f"An error occurred: {e}")
