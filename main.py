import requests, json


def main():
    username = str(input("Enter your github username: "))
    r = requests.get(f"https://api.github.com/users/{username}/events")
    print(json.dumps(r.json(), indent=4))

main()