import requests

answer = requests.get("https://pypi.org/pypi/requests/json")
data = answer.json()

print(answer.status_code)
print(data["info"]["version"])
