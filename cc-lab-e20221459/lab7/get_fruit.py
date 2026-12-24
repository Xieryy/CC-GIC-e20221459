import json
import requests

url = 'https://6t9sljfw60.execute-api.us-east-1.amazonaws.com/v1'
fruit = 'Apple'
color = 'Red'

final_url = f'{url}/fruit/{fruit}'

response = requests.get(
    final_url,
    params={'color': color}
)

print(json.dumps(response.json(), indent=4))
