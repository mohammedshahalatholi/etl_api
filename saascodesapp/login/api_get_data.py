import requests

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        response_dict = response.json()
        return response_dict
    else:
        return {"error": "Failed to retrieve data"}
    





def transform_data(data):
   
    transformed = []
    print(data["products"])
    for item in data["products"]:
            title = item[0]
            price = item[1]
            rating = item[2]

            transformed.append({"title": title, "price": price, "rating": rating})
    return {"products": transformed}


def store_data(data):
    for item in data["products"]:

        print(f"Title: {item['title']}, Price: {item['price']}, Rating: {item['rating']}")

if __name__ == "__main__":
    data = fetch_data("http://127.0.0.1:8000/login/get_data_api/")
    transformed_data = transform_data(data)
   # print(transformed_data)
    store_data(transformed_data)
   
