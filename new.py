from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import ssl
import os

# Use the correct MongoDB Atlas connection string with your username and password
uri = "mongodb+srv://AGGYGAMING09_DB_USER:anuragsharma2006@cluster0.ryzmfmy.mongodb.net/?appName=Cluster0&ssl=true&tlsAllowInvalidHostnames=true&tlsAllowInvalidCertificates=true"

# Disable SSL verification at the environment level
os.environ['PYTHONHTTPSVERIFY'] = '0'

client = MongoClient(uri, server_api=ServerApi('1'))
var = 'sample_mflix'
var2 = 'movies'
DB = client[var]
Collection = DB[var2]
cursor = Collection.find()
#for doc in cursor 
print(cursor [6])
   # print(doc)