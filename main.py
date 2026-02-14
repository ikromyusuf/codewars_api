import requests

username = "ikromyusupov"
url = f"https://www.codewars.com/api/v1/users/{username}"

response = requests.get(url)
# text = response.text
# print(response.json())
if response.status_code == 200:
    data = response.json()
    print(f"User: {data['name']}")
    print(f"Username: {data['username']}")

    print(f"Honor: {data['honor']}")
    print(f"Rank: {data['ranks']['overall']['name']}")
    print(f"Problems count: {data['codeChallenges']['totalCompleted']}")

else:
    print(f"{response.status_code} error!")