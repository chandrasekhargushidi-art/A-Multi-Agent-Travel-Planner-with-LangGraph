from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(
    api_key= os.getenv("TAVILY_API_KEY")
)


def tavily_search(query):
    response = client.search(
        query= query,
        max_results= 5
    )

    results = []

    for i, r in enumerate(response["results"], 1):
        title   = r.get("title", "Unknown")
        url     = r.get("url", "")
        snippet = r.get("content", "").strip()
        # Keep only the first 300 characters to avoid wall-of-text
        if len(snippet) > 300:
            snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

        results.append(f"{i}. **{title}**\n   {url}\n   {snippet}")

    return "\n\n".join(results)

"""
query = "Best places to visit in Paris"



response = {
    "query": "Best places to visit in Paris",

    "results": [
        {
            "title": "Top 10 Places to Visit in Paris",
            "url": "https://example.com/paris-places",
            "content": "Paris is one of the most beautiful cities in the world. Popular attractions include the Eiffel Tower, Louvre Museum and Notre-Dame Cathedral.",
            "score": 0.98
        },

        {
            "title": "Paris Travel Guide",
            "url": "https://example.com/paris-guide",
            "content": "Paris offers many attractions, including museums, gardens, historic buildings and beautiful streets.",
            "score": 0.95
        },

        {
            "title": "Best Tourist Attractions in Paris",
            "url": "https://example.com/attractions",
            "content": "Visitors can explore the Eiffel Tower, Arc de Triomphe and Palace of Versailles.",
            "score": 0.92
        }
    ],

    "response_time": 1.5,
    "request_id": "abc123"
}
"""

