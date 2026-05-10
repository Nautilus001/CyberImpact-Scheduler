import json
import requests
from app import api_key

def ping(api_key=api_key):
    r = requests.get("https://api.cyberimpact.com/ping", headers={"Authorization": f"Bearer {api_key}"})
    if r.status_code == 200: 
        return True
    return False

def get_templates(api_key=api_key):
    templates = []
    r = requests.get("https://api.cyberimpact.com/templates", headers={"Authorization": f"Bearer {api_key}"})
    for template in json.loads(r.text)['template']:
        templates.append((template['title'], int(template['id'])))
    return templates
