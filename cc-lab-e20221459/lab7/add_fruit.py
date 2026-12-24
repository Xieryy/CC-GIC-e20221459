import json
import requests

url = 'https://6t9sljfw60.execute-api.us-east-1.amazonaws.com/v1'

new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

# Add a new fruit
final_url = f'{url}/fruit'
response = requests.post(final_url, json=new_fruit)

print("POST response:")
print(response.status_code)
print(response.text)

# Retrieve the newly added fruit
final_url = f'{url}/fruit/Grapes'
response = requests.get(final_url, params={'color': 'Green'})

print("\nGET response:")
print(json.dumps(response.json(), indent=4))
