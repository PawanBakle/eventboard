from .catApi import fetch_catapi


ADAPTERS = {
    'cat_api':{
        'url':"https://api.thecatapi.com/v1/images/search",
        "sources":fetch_catapi
    },
    'dog_api':{
        'url':"https://api.thecatapi.com/v1/images/search",
        "sources":fetch_catapi
    },
    'kutta_api':{
        'url':"https://api.thecatapi.com/v1/images/search",
        "sources":fetch_catapi
    }
}
