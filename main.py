import os
import requests
from dotenv import load_dotenv

load_dotenv()

OCTEN_API_KEY = os.getenv("OCTEN_API_KEY")
TINYFISH_API_KEY = os.getenv("TINYFISH_API_KEY")


def search_with_octen(query):
    """Search using Octen API"""
    url = "https://api.octen.ai/search"
    
    headers = {
        "Authorization": f"Bearer {OCTEN_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "query": query,
        "count": 5
    }
    
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 200:
        return response.json()
    else:
        print("Error from Octen:", response.status_code, response.text)
        return None


def search_with_tinyfish(query):
    """Search using TinyFish API"""
    url = "https://api.search.tinyfish.ai"
    
    headers = {
        "X-API-Key": TINYFISH_API_KEY
    }
    
    params = {
        "query": query
    }
    
    response = requests.get(url, headers=headers, params=params)
    
    if response.status_code == 200:
        return response.json()
    else:
        print("Error from TinyFish:", response.status_code, response.text)
        return None


# ======================
# MAIN PROGRAM STARTS HERE
# ======================

if __name__ == "__main__":
    query = input("\nEnter your search query: ")
    
    print("\n" + "="*50)
    print("Searching with OCTEN...")
    print("="*50)
    
    octen_result = search_with_octen(query)
    
    if octen_result:
        results = octen_result.get("data", {}).get("results", [])
        for i, item in enumerate(results, 1):
            print(f"\n{i}. {item.get('title')}")
            print(f"   URL: {item.get('url')}")
            print(f"   Highlight: {item.get('highlight', '')[:150]}...")