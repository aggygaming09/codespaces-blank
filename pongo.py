#from typing_extensions import runtime
from xml.etree.ElementPath import find

from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import ssl
import os

# Use the correct MongoDB Atlas connection string with your username and password
uri = "mongodb+srv://AGGYGAMING09_DB_USER:anuragsharma2006@cluster0.ryzmfmy.mongodb.net/?appName=Cluster0&ssl=true&tlsAllowInvalidHostnames=true&tlsAllowInvalidCertificates=true"

# Disable SSL verification at the environment level
os.environ['PYTHONHTTPSVERIFY'] = '0'

client = MongoClient(uri, server_api=ServerApi('1'))
var = 'anurag321'
var2 = 'admin1'
DB = client[var]
Collection = DB[var2]
cursor = Collection.find({})
for doc in cursor:
    print(doc)
print (cursor[7])
# info = {anurag sharmahdoefohffwoiehfowhfowhfociwfdhiewqfedwfnlkceeohrirhieohodsneqkwjfdoeiwhfoehfowafierhiehrffnewhfronbfjsdgfqagfdsdnfgjrotfowifhweohtiohfgsd'fnsnvcdsewoi'horihywfhdsjlknbfjbsjhsjafhjshewdorhtownjfglksdjshwehofsfhdsflerhoiehfoeuhr]]]']]
#     "name": "]] ",
#     "email": "aggygami#ngclint@gmail.com",
#     "movie_id": "573a1390f29313caabcd4323",
#     "text":
#     "Quisquam doloremque odio nostum enim accusantium deleniti. Itaque mag…",
#     "date": "1983-02-24T17:57:37.000+00:00"
# }

datake=[{
    "name": "prajapati dala",
    "email": "bhai ka bhirt hday@700",
    "movie_id": "573a1390f29313caabcd4323", 
    "text": " unsuccessfully inserted",
    "date": "2006-03-07T07:15:16.000+00:00"
},
{
    "name": "bhai bhai ",
    "email": "bhai ka firse bhirt hday@600",
    "movie_id": "73a1391f29313caabcd80db", 
    "text": " unsuccessfully inserted",
    "date": "2006-01-07T07:15:16.000+00:00"
}
]
result = Collection.insert_many(datake)
#cursorbhai = Collection.delete_many({"rated":"g"}),
                              #     {"$set":{"year":"2026"}})
    
#print(cursorbhai)   
    
    #{"runtime":120})
#print(cursorbhai)
#collection.update_one({"runtime";120})

#({"rated": "g", "$or": {"year": {"$lt": 2000}}});
    
#({"$or": [{"rated": "PASSED"}, {"runtime": {"$gt": 1921}}]})
#({ 
#    "rated":"PASSED",
 #   "runtime" : {"$gt":1921}
  #                  });     
#for doc in cursorbhai:
 #   print(doc)


###cursor = db.inventory.find({"$or": [{"status": "A"}, {"qty": {"$lt": 30}}s