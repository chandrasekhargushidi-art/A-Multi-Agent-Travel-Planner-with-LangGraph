"""from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

res = search_flights("Plan a 7 days Japan trip from India")

# res = tavily_search("best hotels in andhra pradesh")
print(res)"""

import os

print("Tracing:", os.getenv("LANGSMITH_TRACING"))
print("Endpoint:", os.getenv("LANGSMITH_ENDPOINT"))
print("Project:", os.getenv("LANGSMITH_PROJECT"))

key = os.getenv("LANGSMITH_API_KEY")
print("Key exists:", bool(key))
print("Key prefix:", key[:7] if key else None)