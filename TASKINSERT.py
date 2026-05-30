from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import ssl
import os

Uri = "mongodb+srv://AGGYGAMING09_DB_USER:anuragsharma2006@cluster0.ryzmfmy.mongodb.net/?appName=Cluster0&ssl=true&tlsAllowInvalidHostnames=true&tlsAllowInvalidCertificates=true"

os.environ['PYTHONHTTPSVERIFY'] = '0'

client = MongoClient(Uri, server_api=ServerApi('1'))
var ="task"
var2 ="task_list"
DB = client[var]
Collection = DB[var2]
cursor=Collection.find({}).limit(1)
for doc in cursor:
     print(doc)

data={
     
     "assign": "bhaikabhirthday@700",
    "title":"",
    "discription":"",
    "status":"deploying"
     }
result = Collection.insert_one(data)