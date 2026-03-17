import os
import requests
from tavily import TavilyClient
from langchain_groq import ChatGroq

# ================= TOOLS =================

def get_price_history(coin="bitcoin"):
    url = f"https://api.coingecko.com/api/v3/coins/{coin}/market_chart"
    params = {"vs_currency": "usd", "days": 7}
    data = requests.get(url, params=params).json()
    prices = data["prices"]
    return [{"timestamp": p[0], "price": p[1]} for p in prices]

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def get_crypto_news(coin):
    results = tavily_client.search(
        query=f"{coin} cryptocurrency news",
        max_results=5
    )
    return results["results"]


# ================= AGENTS =================

model = ChatGroq(
    temperature=0,
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

def get_news(coin: str):
    """Fetches the latest news for a given coin using Tavily."""
    try:
        news = get_crypto_news(coin)
        return news
    except Exception as e:
        return f"Error fetching news for {coin}: {e}"

def get_price(coin: str):
    """Fetches the price history for a given coin using CoinGecko."""
    try:
        price_data = get_price_history(coin)
        return price_data
    except Exception as e:
        return f"Error fetching price history for {coin}: {e}"

def analyze_sentiment(news):
    prompt = f"""
    Classify sentiment for these crypto news:

    {news}

    Return:
    bullish / neutral / bearish
    """
    try:
        response = model.invoke(prompt)
        return response.content
    except Exception as e:
        return f"Error analyzing sentiment: {e}"

def analyze_risk(coin: str, sentiment: str, price_data: list):
    """Analyzes the risk of a coin based on its sentiment and recent price history."""
    prompt = f"""
    You are a crypto risk analyst. Give a brief risk assessment for {coin} based on:
    
    1. Overall Sentiment: {sentiment}
    2. Recent Price History (last 7 days): {price_data}
    
    Provide a Risk Level (Low / Medium / High) and a 1-2 sentence rationale.
    """
    try:
        response = model.invoke(prompt)
        return response.content
    except Exception as e:
        return f"Error analyzing risk: {e}"

def generate_report(coin: str, news: list, sentiment: str, price_data: list, risk_assessment: str):
    """Generates a final comprehensive markdown report synthesizing all gathered data."""
    prompt = f"""
    Generate a comprehensive Crypto Analysis Report for {coin} formatted in Markdown.

    Include the following sections based on the provided data:
    1. Executive Summary
    2. News & Sentiment Analysis
    3. Price Trend Analysis
    4. Risk Assessment
    
    Data:
    - News: {news}
    - Sentiment: {sentiment}
    - Price Data: {price_data}
    - Risk Assessment: {risk_assessment}
    
    Keep the report professional, concise, and easy to read. Let the numbers and facts speak for themselves.
    """
    try:
        response = model.invoke(prompt)
        return response.content
    except Exception as e:
        return f"Error generating report: {e}"
