from django.shortcuts import render

# # Create your views here.
# from adapters import *
# from fetcher import SOURCE_REGISTRY
# ITS GONNA HAVE A REPO FOR ALL ADAPTER'S SOURCE
# NAME OF THE ADAPTER, its url & its source(py file)

# from .adapters import ADAPTERS
# SOURCE_REGISTRY = {
#     'cat_api': {"url":"https://api.thecatapi.com/v1/images/search",
#                 "adapter": fetch_coindesk
#                 }
# }
import os
import django
import sys
import requests
import json
import logging
logger = logging.getLogger()
# Corrected imports

django.setup()
from .adapters import ADAPTERS
from .models import Eves 

# passing single URLS
# def fetch_api(key):
#     # so i am passing a string not KEY, thus i need to use a OBJ to access the str AS key

#     # a source is a simple name of the adapter we want to use
#     # suppose source is catApi, i fetch catapi
#     # url = ADAPTERS.key.get('url','') WRONG
#     headers_auth = ADAPTERS.get(key,'').get('headers_auth','')
#     params = ADAPTERS.get(key,'').get('params','')
#     url = ADAPTERS.get(key,'').get('url','')
#     try:
#         res = requests.get(url,headers=headers_auth,params=params)
#         res.raise_for_status()
#         raw = res.json()
#     except requests.RequestException as e:   
#         logger.exception(f"{key} fetch failed")
#         return
#         # now calling the api to return normalized val
#         # safe to use get 
#     fetch_us = ADAPTERS.get(key,'').get('sources','')(raw)
#     # fetch_us = ADAPTERS[key].get('sources','')(raw) error prone
#     if not fetch_us:
#         print('NO EVENT FOUND')
#         return
        
#     Eves.objects.create(**fetch_us)
    # print(fetch_us)


# for key in ADAPTERS:
#     # data = json.loads(i) json loads when passing '{}' not {}
#     fetch_api(key)

def dashboard(request):
    # all_data = Eves.objects.order_by('-userId')[:10]
    all_data = Eves.objects.order_by('-timestamp')[:10]
    # all_data = Eves.objects.order_by('-userId')[:10:-1]
    return render(request,'events/dashboard.html',{'all_data':all_data})

# fetch_api('cat_api')