import requests


def get_all_items():
    url = "http://127.0.0.1:8000/getall"
    response = requests.get(url)

    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        return f"output: {response}"

def add_item(new_item):
    url = f'http://127.0.0.1:8000/add-item/{new_item}'
    response = requests.post(url)
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        return response
def add_item_by_index(index, new_item):
    # url = f'http://127.0.0.1:8000/add_item_byindex?index={index}&new_item={new_item}'
    
    url = 'http://127.0.0.1:8000/add_item_byindex'
    params = {
        'index': index,
        'new_item': new_item
    }
    response = requests.post(url, params=params)
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        return response
if __name__ == '__main__':
    # print(get_all_items())
    print(add_item_by_index(1, 450))

if __name__ == '__main__':
    print(get_all_items())