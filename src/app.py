from fastapi_offline import FastAPIOffline

app = FastAPIOffline()

mylist = [100, 700, 780]

@app.get('/home') #root addres
def get_home():
    return {'Welcom' : 'To My Website Based'}


@app.get('/') #root addres
def get_home():
    return {'HELLO' : 'WORLD'}
    
@app.get('/getall') #root addres
def get_home():
    return {'items' : mylist}

@app.post('/add-item/{new_item}')
def add_item(new_item:int):
    mylist.append(new_item)
    return {'ithems with mew number': mylist}


@app.post('/add-item-byindex}')
def add_item_by_index(index:int, new_item:int):
    if index < len(mylist):
        mylist.insert(index, new_item)
        return f"{new_item} inserted in index {index}"
    else:
        return f"index {index} out of range"


@app.post('/delete-item/{index}')
def delete_item_by_index(index:int):
    if index < len(mylist):
        temp = mylist.pop(index)
        return f"{temp} deledet fom my list"
    else:
        return f"index {index} out of range"

@app.post('/remove-item/')
def delete_item_by_index(item:int):
    if item in mylist:
        mylist.remove(item)
        return f"my list after remove : {mylist}"
    else:
        return f"{item} not found"

@app.put('/update-by-index/')
def update_by_index(index:int, new_item:int):
    if index < len(mylist):
        mylist[index]= new_item
        return f"my list after update {mylist}"
    else:
        return F"index {index} out of range"

@app.put('/update-by-item')
def update_by_item(old_item:int, new_item:int):
    if old_item in mylist:
        index = mylist.index(old_item)
        mylist[index] = new_item
        return f"mylist after update: {mylist}"
    else:
        return f"{old_item} not found in mylist"