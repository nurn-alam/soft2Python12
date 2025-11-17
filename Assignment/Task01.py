import requests

# URL for the random Chuck Norris joke
url = "https://api.chucknorris.io/jokes/random"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    joke = data['value']
    print("Here's a random Chuck Norris joke for you:")
    print(joke)
else:
    print("Failed to fetch a joke. Try again later.")
