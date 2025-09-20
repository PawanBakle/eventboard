from .catApi import fetch_catapi
from .coindeskApi import fetch_coindesk


ADAPTERS = {
    'cat_api':{
        'url':"https://api.thecatapi.com/v1/images/search",
        "sources":fetch_catapi
    },  
    'coin_desk':{
        'headers_auth' : {
    'Authorization': '8314ecd632e46a12d2eb152b6aec4b4f109e14a9fdf7b26a6a4b0c1b48e846f7'
    },
    'params' : {
        'market': 'ccix',
        'instruments': 'BTC-USD'
    },
    'url':'https://data-api.coindesk.com/index/cc/v1/latest/tick?apply_mapping=true',
    "sources": fetch_coindesk
    },
    # 'finnhub':{
    #     'headers_auth':{
    #         'Authorization' : 'd37932pr01qtvbtkkuqgd37932pr01qtvbtkkur0'
    #     },
    #     'url':"https://api.thecatapi.com/v1/images/search",
    #     "sources":fetch_coindesk
    # }
}
