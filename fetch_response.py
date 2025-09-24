import requests
import json


headers = {
    "User-Agent":"PostmanRuntime/7.47.1",
    "Accept":"*/*",
    "Accept-Encoding":"gzip, deflate, br",
    "Connection":"keep-alive"
}
web = requests.get("https://www.adidas.com/plp-app/_next/data/P_3zqzrKt0CgeRuEJxcH_/us/search.json?q=soccer&division=shoes&path=us",headers=headers)
with open("adidas.txt", "wb") as f1:
    f1.write(web.content)