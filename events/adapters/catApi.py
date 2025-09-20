import json
import requests
import uuid
import datetime
data = requests.get('https://api.thecatapi.com/v1/images/search')
# print(data.payload)
# data = json.loads(url)
print(data)
pr = data.json()
print(data.json())
print(pr[0]['width'])

# will take raw json from coindesk API and convert into model specific table COLUMNS
# SO made an adapter and its returning normalized value FOR 1 API

# NORMALIZING INCOMING API'S and returning normie for MODELS
# SO ANY FAILURES WILL BE HANDLED HERE, LIKE FAILED FETCH, DROPPED KEYS, ETC, need to handle it gracefully
def fetch_catapi(raw_json):
    normie = data.json()
    get_id = str(uuid.uuid4())
    return {
        "userId" : str(get_id),
        "source":"catapi",
        "event_type":"cat_posted",
        "payload": data.json(),
        "normalized_value": raw_json[0]['width'],
        "timestamp":datetime.datetime.now()
    }

# https://api.thecatapi.com/v1/images/search
# import requests
# from django.shortcuts import render
# from .models import UserData
# from .adapters import ADAPTERS

# def get_api(request):
#     source = request.GET.get("source")
#     if source not in ADAPTERS:
#         return render(request, "feed/error.html", {"error": "Unsupported source"})

#     adapter = ADAPTERS[source]
#     url = adapter["url"]

#     try:
#         resp = requests.get(url, timeout=5)
#         resp.raise_for_status()
#         raw = resp.json()
#     except Exception as e:
#         return render(request, "feed/error.html", {"error": str(e)})

#     user_dict = adapter["normalizer"](raw)
#     if not user_dict:
#         return render(request, "feed/error.html", {"error": "No user found"})

#     user_obj = UserData.objects.create(**user_dict)

#     return render(request, "feed/third_party.html", {"data": user_obj})
