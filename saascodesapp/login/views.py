from django.shortcuts import render
import requests
from django.http import JsonResponse

# Create your views here.
def login_page(request):

    return(render(request,'static/login_page.html'))

def get_data_api(request):
    data=requests.get('https://dummyjson.com/products')
    data=data.json()
    products=[]
    for product in data['products']:
        if product['price'] > 5:
            products.append((product['title'],product['price'],product['rating']))
    
    return(JsonResponse({'products': products}))



#def send_DATA(request, products):
    

def signup_page(request):
    return(render(request,'static/signup_page.html'))