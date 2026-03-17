from typing import TypedDict, Any
from langgraph.graph import StateGraph, END

from agents import get_news, analyze_sentiment, get_price, analyze_risk, generate_report

class AgentState(TypedDict):
    coin: str
    news: Any
    sentiment: str
    price: list
    risk: str
    report: str

def news_node(state: AgentState):
    news = get_news(state["coin"])
    return {"news": news}

def sentiment_node(state: AgentState):
    sentiment = analyze_sentiment(state["news"])
    return {"sentiment": sentiment}

def price_node(state: AgentState):
    price = get_price(state["coin"])
    return {"price": price}

def risk_node(state: AgentState):
    risk = analyze_risk(state["coin"], state["sentiment"], state["price"])
    return {"risk": risk}

def report_node(state: AgentState):
    report = generate_report(state["coin"], state["news"], state["sentiment"], state["price"], state["risk"])
    return {"report": report}

builder = StateGraph(AgentState)

builder.add_node("news", news_node)
builder.add_node("sentiment", sentiment_node)
builder.add_node("price", price_node)
builder.add_node("risk", risk_node)
builder.add_node("report", report_node)

builder.set_entry_point("news")

builder.add_edge("news", "sentiment")
builder.add_edge("sentiment", "price")
builder.add_edge("price", "risk")
builder.add_edge("risk", "report")
builder.add_edge("report", END)

graph = builder.compile()
