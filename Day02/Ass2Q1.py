import requests

try:
    url = "https://jsonplaceholder.typicode.com/posts"
    resp = requests.get(url)
    resp.raise_for_status() 

    result = resp.json()
    print("result type:", type(result))
    for item in result:
        print(item)
except Exception as err:
    print("ERROR:", err)