import json
import requests
import uuid
import datetime
# api_key = '8314ecd632e46a12d2eb152b6aec4b4f109e14a9fdf7b26a6a4b0c1b48e846f7'
url = 'https://data-api.coindesk.com/index/cc/v1/latest/tick?apply_mapping=true'

headers_auth = {
    'Authorization': '8314ecd632e46a12d2eb152b6aec4b4f109e14a9fdf7b26a6a4b0c1b48e846f7'
}

headers_x_api = {
    'X-API-Key': '8314ecd632e46a12d2eb152b6aec4b4f109e14a9fdf7b26a6a4b0c1b48e846f7'
}
params = {
    'market': 'ccix',
    'instruments': 'BTC-USD'
}
try:
    response = requests.get(url, headers=headers_auth, params=params)
    response.raise_for_status()  # Raise an exception for HTTP errors
    data = response.json()
    print("Data with Authorization header:")
    print(data.get('Data',{}).get('BTC-USD',{}).get('TYPE',0))
except requests.exceptions.RequestException as e:
    print(f"Error with Authorization header: {e}")


# JUST TAKING JSON DATA
def fetch_coindesk(data):
    get_id = uuid.uuid4()
    return {
        "userId" : str(get_id),
        "source":"coindeskApi",
        "event_type":"UTC price",
        "payload": data,
        "normalized_value": data.get('Data',{}).get('BTC-USD',{}).get('TYPE',0),
        "timestamp":datetime.datetime.now()
    }
# header = '8314ecd632e46a12d2eb152b6aec4b4f109e14a9fdf7b26a6a4b0c1b48e846f7'
