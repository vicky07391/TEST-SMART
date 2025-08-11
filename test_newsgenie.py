"""
Test script for NewsGenie
Demonstrates functionality and validates implementation
"""
import sys
import os
import asyncio

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.chatbot.query_classifier import QueryClassifier
from src.api.news_api import NewsAPI
from src.api.web_search import WebSearch
from src.workflow.newsgenie_workflow import NewsGenieWorkflow
import config

def test_query_classifier():
    """Test the query classifier functionality"""
    print("🧪 Testing Query Classifier...")
    
    classifier = QueryClassifier()
    
    test_queries = [
        "Show me the latest technology news",
        "Hello, how are you?",
        "What is artificial intelligence?",
        "Tell me about the weather",
        "Breaking news today"
    ]
    
    for query in test_queries:
        classification = classifier.classify_query(query)
        print(f"Query: '{query}'")
        print(f"Classification: {classification['type']} (confidence: {classification['confidence']})")
        if 'category' in classification:
            print(f"Category: {classification['category']}")
        print("-" * 50)

def test_news_api():
    """Test the news API functionality"""
    print("\n📰 Testing News API...")
    
    news_api = NewsAPI()
    
    # Test different categories
    categories = ["technology", "business", "sports"]
    
    for category in categories:
        print(f"\nFetching {category} news...")
        try:
            news_data = news_api.get_news_by_category(category)
            
            if news_data.get('status') == 'success':
                articles = news_data.get('articles', [])
                print(f"✅ Found {len(articles)} articles for {category}")
                
                if articles:
                    # Show first article details
                    first_article = articles[0]
                    print(f"📰 Title: {first_article.get('title', 'No title')}")
                    print(f"📰 Source: {first_article.get('source', {}).get('name', 'Unknown')}")
                    print(f"📅 Published: {first_article.get('publishedAt', 'Unknown date')}")
            else:
                print(f"❌ Error: {news_data.get('message', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ Exception: {str(e)}")

def test_web_search():
    """Test the web search functionality"""
    print("\n🔍 Testing Web Search...")
    
    web_search = WebSearch()
    
    test_queries = [
        "artificial intelligence trends 2024",
        "latest technology developments",
        "climate change news"
    ]
    
    for query in test_queries:
        print(f"\nSearching for: '{query}'")
        try:
            search_data = web_search.search_information(query)
            
            if search_data.get('status') == 'success':
                results = search_data.get('results', [])
                print(f"✅ Found {len(results)} search results")
                
                if results:
                    # Show first result details
                    first_result = results[0]
                    print(f"📰 Title: {first_result.get('title', 'No title')}")
                    print(f"🔗 Link: {first_result.get('link', 'No link')}")
            else:
                print(f"❌ Error: {search_data.get('message', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ Exception: {str(e)}")

async def test_workflow():
    """Test the complete workflow"""
    print("\n🔄 Testing Complete Workflow...")
    
    workflow = NewsGenieWorkflow()
    
    test_queries = [
        "Show me the latest technology news",
        "Hello, how are you?",
        "What is machine learning?",
        "Tell me about the latest sports events"
    ]
    
    for query in test_queries:
        print(f"\nProcessing query: '{query}'")
        try:
            result = await workflow.process_query(query)
            
            if result["success"]:
                print(f"✅ Success: {result['response'][:100]}...")
                print(f"📊 Classification: {result.get('classification', {}).get('type', 'unknown')}")
            else:
                print(f"❌ Error: {result.get('error', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ Exception: {str(e)}")

def test_configuration():
    """Test configuration settings"""
    print("\n⚙️ Testing Configuration...")
    
    print(f"OpenAI API Key configured: {'Yes' if config.OPENAI_API_KEY else 'No'}")
    print(f"News API Key configured: {'Yes' if config.NEWS_API_KEY else 'No'}")
    print(f"Available news categories: {list(config.NEWS_CATEGORIES.keys())}")
    print(f"Chatbot model: {config.CHATBOT_MODEL}")
    print(f"Max tokens: {config.MAX_TOKENS}")
    print(f"Temperature: {config.TEMPERATURE}")

def main():
    """Run all tests"""
    print("🚀 NewsGenie Test Suite")
    print("=" * 50)
    
    # Test configuration
    test_configuration()
    
    # Test individual components
    test_query_classifier()
    test_news_api()
    test_web_search()
    
    # Test complete workflow
    asyncio.run(test_workflow())
    
    print("\n✅ Test suite completed!")
    print("\n📝 Notes:")
    print("- Some tests may fail if API keys are not configured")
    print("- Web search tests require internet connection")
    print("- News API tests require valid API key")
    print("- OpenAI tests require valid API key")

if __name__ == "__main__":
    main() 