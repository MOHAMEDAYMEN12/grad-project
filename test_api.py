import requests
import json

url = 'http://127.0.0.1:8000/graphql/'
query = """
    query SearchProducts($search: String) {
        searchProducts(search: $search) {
            name
            price
            market
        }
    }
"""
variables = {"search": "Samsung"}

try:
    response = requests.post(url, json={'query': query, 'variables': variables})
    print(f"Status Code: {response.status_code}")
    print("Response:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")
