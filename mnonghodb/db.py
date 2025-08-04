import pymongo

myclient = pymongo.MongoClient("mongodb://localhost:27017/")


dblist = myclient.list_database_names()
if "databasemanagementstudent" in dblist:
  print("The database exists.")
else:
    mydb = myclient["use databasemanagementstudent"]
def insert(id,name):
    return mydb.insert({id:id,name:name})
def update(id,name):
    return mydb.update({"name":name},{$set{"name": name}})
def delete(id,name):
    if id!=0:
       return   mydb.remove(id)
    else:
       return  mydb.remove(name)
def find(id,name):
       return  mydb.find(id)        

okb=False
updateb=False
deleteb=False
findb=False
def checkstate():
    if insert=true:
       return okb
    elif update=true:
       return updateb
    elif delete= 
if okb=True:
   insert(id,name)
elif updateb=True:
   update(id,name)
elif deleteb=True:
    delete(id,name)
elif findb=True:
    find(id,name)
