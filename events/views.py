from django.shortcuts import render

# # Create your views here.
# from adapters import *
# from fetcher import SOURCE_REGISTRY
# ITS GONNA HAVE A REPO FOR ALL ADAPTER'S SOURCE
# NAME OF THE ADAPTER, its url & its source(py file)
from adapters import ADAPTERS
from models import Event
# from .adapters import ADAPTERS
# SOURCE_REGISTRY = {
#     'cat_api': {"url":"https://api.thecatapi.com/v1/images/search",
#                 "adapter": fetch_coindesk
#                 }
# }
def fetch_api(source):
    # a source is a simple name of the adapter we want to use
    # suppose source is catApi, i fetch catapi

    source_fetcher = ADAPTERS[source]

    # then inside catApi obj i have url key
    url = source_fetcher['url']

    # now calling the api to return normalized val
    fetch_us = source_fetcher['sources'](url)
    Event.objects.create(**fetch_us)
    print(fetch_us)

fetch_api('cat_api')