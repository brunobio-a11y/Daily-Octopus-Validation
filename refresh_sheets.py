import os
import requests

url = os.environ['APPS_SCRIPT_URL']
token = os.environ['APPS_SCRIPT_TOKEN']

response = requests.get(url, params={'token': token})
response.raise_for_status()

print(response.text)
