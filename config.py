"""
Configuration settings for NewsGenie
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
OPENAI_API_KEY = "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"
NEWS_API_KEY = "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"

# News API Configuration
NEWS_API_BASE_URL = "https://newsapi.org/v2"
NEWS_CATEGORIES = {
    "technology": "technology",
    "business": "business", 
    "sports": "sports",
    "entertainment": "entertainment",
    "health": "health",
    "science": "science",
    "general": "general"
}

# Chatbot Configuration
CHATBOT_MODEL = "gpt-3.5-turbo"
MAX_TOKENS = 1000
TEMPERATURE = 0.7

# Web Search Configuration
SEARCH_ENGINE = "duckduckgo"
MAX_SEARCH_RESULTS = 5

# UI Configuration
STREAMLIT_PAGE_TITLE = "NewsGenie - AI News Assistant"
STREAMLIT_PAGE_ICON = "📰"
STREAMLIT_LAYOUT = "wide"

# Error Messages
ERROR_MESSAGES = {
    "api_key_missing": "API key not found. Please check your environment variables.",
    "api_call_failed": "Failed to fetch data from API. Please try again later.",
    "no_news_found": "No news found for the specified category or query.",
    "invalid_query": "Invalid query format. Please rephrase your question.",
    "network_error": "Network error occurred. Please check your internet connection."
}

# Fallback Configuration
FALLBACK_ENABLED = True
MAX_RETRIES = 3
RETRY_DELAY = 1  # seconds

# Session Configuration
SESSION_TIMEOUT = 3600  # 1 hour
MAX_CONVERSATION_HISTORY = 50 